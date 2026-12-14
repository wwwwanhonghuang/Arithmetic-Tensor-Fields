"""Rebuild the manuscript evidence index and check the worked examples with integers."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
import io
from itertools import product
from math import ceil, prod
from pathlib import Path
import re

from build import BOOK, HERE, PARTS, TEX, WORKS

# Primary discussion. Some shared facts also appear as inputs to later studies.
SECTIONS = {
    "I": {"F01": "2", "F02": "2", "F03": "2", "F04": "2", "I-A": "3", "I-B": "4-5"},
    "II": {"II-A": "4", "II-B": "3"},
    "III": {"F05": "2", "D1": "3", "D2": "3", "D3": "4-5", "D4": "5"},
    "IV": {"D5": "2", "D5a": "3", "D6": "4", "IV-A": "5"},
    "V": {"V-A": "3-4", "V-B": "5-6"},
    "VI": {"VI-A": "2-3", "VI-B": "4"},
    "VII": {"VII-A": "3-5"},
    "VIII": {"VIII-A": "2-3", "VIII-B": "4-5"},
    "IX": {"IX-A": "2, 4-6", "IX-B": "7"},
}


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def read_table(name, key="id"):
    with (HERE.parent / name).open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    result = {r[key]: r for r in rows}
    require(len(result) == len(rows), "duplicate key in " + name)
    return result


def evidence():
    claims = read_table("03/Claims.csv")
    proofs = read_table("04/Status.csv")
    audit = read_table("05/Audit.csv")
    names = read_table("04/ProofIndex.csv", "reference")
    statements = (HERE.parent / "05/Statements.txt").read_text()
    declared = set(re.findall(r"^@?(ATF\.[\w.]+)", statements, re.M))
    locations = {key: (paper, sec) for paper, loc in SECTIONS.items() for key, sec in loc.items()}
    require(len(locations) == sum(map(len, SECTIONS.values())) == 26, "claim count")
    require(claims.keys() == proofs.keys() == audit.keys() == locations.keys(), "claim links")
    result = io.StringIO()
    writer = csv.writer(result, lineterminator="\n")
    writer.writerow(["id", "paper", "sections", "claim", "scope", "round4_scope",
                     "lean_declarations", "audit_note", "audit_finding", "limit"])
    for key, (paper, sec) in locations.items():
        review, record = audit[key], proofs[key]
        refs = [names[item]["lean_name"] for item in record["proof_references"].split()]
        refs.extend("ATF.Audit." + name for name in review["new_lean"].split())
        require(set(refs) <= declared, "missing Lean type for " + key)
        require((review["scope"] == "written") == (not refs), "scope for " + key)
        require(review["scope"] == record["scope"], "scope mismatch " + key)
        source = review["review"] + ".md"
        require((HERE.parent / "05" / source).is_file(), "missing note " + key)
        writer.writerow([key, paper, sec, claims[key]["claim"], review["scope"],
                         record["verified_scope"], " ".join(refs), "../05/" + source,
                         review["finding"], review["limit"]])
    return result.getvalue()


def manuscripts():
    cites, labels = set(), set()
    for part in PARTS:
        s = (TEX / (part + ".tex")).read_text()
        require(s.startswith(r"\startstudy{" + part + "}"), "wrong study " + part)
        terms = re.findall(r"\\terms\{([^}]+)\}", s)
        require(len(terms) == 1 and 1 <= len(terms[0].split(",")) <= 5, "keywords " + part)
        secs = re.findall(r"\\section\{([^}]+)\}", s)
        require(secs[0] == "Introduction" and len(secs) >= 5, "sections " + part)
        require(all(int(n) <= len(secs) for sec in SECTIONS[part].values()
                    for n in re.findall(r"\d+", sec)), "section range " + part)
        ids = re.findall(r"\\checks\{([^}]+)\}", s)
        require(len(ids) == 1, "missing evidence statement " + part)
        expanded = ids[0].replace("F01--F04", "F01, F02, F03, F04").replace("D1--D4", "D1, D2, D3, D4")
        require(expanded.split(", ") == list(SECTIONS[part]), "claim coverage " + part)
        listed = re.findall(r"\\label\{([^}]+)\}", s)
        require(len(listed) == len(set(listed)) and labels.isdisjoint(listed), "labels " + part)
        labels.update(listed)
        used = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", s))
        require(used <= set(listed), "nonlocal reference " + part)
        keys = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", s) for k in group.split(",")}
        require(keys and keys <= WORKS.keys(), "citation " + part)
        cites.update(keys)
        require(s.count(r"\begin{plate}") == s.count(r"\legend{") >= 1, "figure " + part)
    for file in [HERE / (BOOK + ".pdf"), HERE / "Paper_IX.pdf",
                 *(HERE / "papers" / ("Paper_" + part + ".pdf") for part in PARTS[:-1])]:
        pdf = file.read_bytes()
        require(pdf.startswith(b"%PDF") and pdf.rstrip().endswith(b"%%EOF"), "PDF " + file.name)
    print(f"Manuscripts: 9 studies, 10 PDFs, {len(cites)} distinct references, 26 claim links.")


def detectors():
    # Two centers, three detectors. Scale all entries to common integer denominators.
    centers = list(product(range(3), repeat=2))
    cells = list(product(centers, repeat=3))
    ncell, height = len(cells), 27**2 * 7**12
    require(ncell == 729 and height == 10090298369529, "II cell count")

    def law(weights, q):
        # K(1/q) has numerator q-1+3*delta over 3q.
        one = {(x, u): prod(q - 1 + 3 * (a == b) for a, b in zip(x, u))
               for x in centers for u in centers}
        nums = [sum(w * prod(one[x, u] for x in cell) for w, u in zip(weights, centers))
                for cell in cells]
        den = 9 * (3*q)**6
        require(sum(nums) == den, "II normalization")
        return nums, den

    target, t = law([1]*9, 49)
    for m, count in [(2, 2), (4, 1)]:
        q = 1 + m * (4*height//m + 1)
        result, d = law([0]*count + [1+count] + [1]*(8-count), q)
        require(sum((x*d-y*t) % m != 0 for x, y in zip(target, result)) == 2, "II residues")
        require(all((x*ncell-t)*(x*d-y*t) > 0 for x, y in zip(target, result)), "II signs")
        require(ncell*sum(abs(x*d-y*t) for x, y in zip(target, result)) <
                d*sum(abs(x*ncell-t) for x in target), "II strict endpoint")
    print("II: all 729 cells, both endpoint constructions pass with exactly two discrepancies.")


def dynamics():
    mat = ((37, 16, 10), (12, 12, 39), (14, 35, 14))
    for i, j in product(range(3), repeat=2):
        require(sum(mat[i][a]*mat[a][j] for a in range(3)) == 567*(2+(i == j)), "III root")
    require([49 - 3*m*int(F(49, 6*m)) for m in (2, 4, 8, 16)] == [25, 25, 25, 49], "IV cost")
    u = (1, -1, 0)
    rows = [[F(4 + (i == j), 13) + F(3*u[i]*u[j], 91) for j in range(3)] for i in range(3)]
    for row in rows:
        require(min(row) > 0 and sum(row) == 1, "IV second target")
    for v, p in [(u, 7), ((1, 1, -2), 13)]:
        require([sum(a*b for a, b in zip(row, v))*p for row in rows] == list(v), "IV modes")
    print("III-IV: three-state root, four denominator optima and two distinct contrast multipliers.")


def residue(x, m=16):
    return (x.numerator * pow(x.denominator, -1, m)) % m


def amplitudes():
    # A uniform average of translations, evaluated in the basis of raw labels.
    def entry(m, word):
        q = 7**m
        return sum(prod(F(q-1+3*(a == h), 3*q) for a in word) for h in range(3))/3

    orbit = 3*entry(1, (0, 0, 0))
    require(orbit == F(43, 343) and [residue(w*orbit) for w in [1, 45, 36]] == [13, 9, 4],
            "V raw orbit")
    ratio = F(3, 7**10+2*7**4)
    require(residue(ratio) == 1 and ratio < F(11, 10**9), "V real ratio")
    for word in product(range(3), repeat=3):
        require(not residue(entry(1, word)-entry(3, word)), "VI subdivision")
    for m, expected, digit in [(1, F(19, 81), 3), (3, F(2241867, 8967697), 11)]:
        event = sum(entry(m, word) for word in [(0, 0, 0), (1, 1, 1), (0, 0, 1), (0, 0, 2)])
        value = entry(m, (0, 0, 1))/event
        require(residue(event, 4) == 2 and value == expected and residue(value) == digit,
                "VI conditional event")
    print("V-VI: orbit residues 13, 9, 4. Conditioning changes four matching bits to three.")


def inverse():
    pairs = [F(1, 7**d) for d in (3, 5, 6)]
    require([residue(x, 64) for x in pairs] == [39, 23, 49], "VII powers")
    require([residue((1-x)/9, 64) for x in pairs] == [10, 26, 16], "VII marginals")
    counts = [ceil(F(2430, 16)/F(7**p - 1, 7**10)**2) for p in (1, 2, 4, 8)]
    require(counts == [336623623443050630, 5259744116297667, 2103897646520, 364653], "VII samples")
    # Binary dimension three. Query images of the code C, reconstruct its annihilator H.
    universe = set(range(8))

    def perp(vs):
        return {x for x in universe if all((x & v).bit_count() % 2 == 0 for v in vs)}

    lines = [{0, x} for x in range(1, 8)]
    codes = [{0}, universe] + lines + [perp(line) for line in lines]
    for code in codes:
        if len(code) in [1, 8]:
            found = universe if len(code) == 1 else {0}
        else:
            x = 0
            for mask in [4, 2, 1]:
                query = 7 ^ mask if len(code) == 4 else mask
                rank = len({z & query for z in code})
                if rank == len(code):
                    x |= mask
            found = {0, x} if len(code) == 4 else perp({x})
        require(found == perp(code), "VIII recovery")
    print("VII-VIII: six-bit marginals, sampling guarantees and all 16 binary codes.")


def language():
    # Enumerate actual rule identities. The two 1-rules carry different mark counts.
    choices = ("0", "1", "1*")
    history = Counter()
    for rules in product(choices, repeat=4):
        word = "".join(rule[0] for rule in reversed(rules))
        history[word, rules.count("1*")] += 1
    table = Counter()
    for (word, marks), count in history.items():
        table[int(word, 2)] += count
    require([history["0101", i] for i in range(3)] == [1, 2, 1], "IX marks")
    require(sum(table.values()) == 81 and sum(v*v for v in table.values()) == 625, "IX counts")
    order = sorted(table, key=lambda x: (-table[x], x))
    tails = [sum(table[x]**2 for x in order[j:]) for j in range(17)]
    require([tails[j] for j in (0, 1, 5, 11, 15, 16)] == [625, 369, 113, 17, 1, 0], "IX tails")
    strict = next(j for j, e in enumerate(tails) if e < 113)
    optimum = [max(strict, sum(v < 2**k for v in table.values())) for k in range(1, 6)]
    require(optimum == [6, 6, 11, 15, 16], "IX threshold")
    for m in (2, 4):
        visible = sorted(x for x in table if table[x] % m)
        for r in (5, 6):
            q = 2**22+1
            # Each lifted vector uses the same denominator q. Store its numerator.
            def atom(word, site, x):
                if word != x:
                    return 0
                return table[x] if site == 0 else 1

            def lift(i, site, x):
                a = atom(order[i], site, x)
                b = atom(visible[i], site, x) if i < len(visible) else 0
                return q*a + (b-a) % m

            factors = [[[lift(i, s, x) for x in range(16)] for s in range(3)] for i in range(r)]
            squared = 0
            for u, v, w in product(range(16), repeat=3):
                output = sum(a[u]*b[v]*c[w] for a, b, c in factors)
                target = table[u] if u == v == w else 0
                error = target*q**3-output
                require(error % m == 0, "IX joint residues")
                squared += error**2
            require((squared-113*q**6)*(11-2*r) > 0, "IX strict threshold")
    print("IX: 81 histories and four rational lifts. All 4096 cells pass each residue test.")
    print("IX: squared error above 113 at five terms, below 113 at six terms for k=1,2.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--index", action="store_true", help="regenerate Evidence.csv before checking")
    args = cli.parse_args()
    target = HERE / "Evidence.csv"
    expected = evidence()
    if args.index:
        target.write_text(expected)
    require(target.read_text() == expected, "stale Evidence.csv")
    manuscripts()
    detectors()
    dynamics()
    amplitudes()
    inverse()
    language()
