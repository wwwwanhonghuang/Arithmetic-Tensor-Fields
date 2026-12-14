from catalogue import refs,stage
import csv
from pathlib import Path
folder=Path('build')
folder.mkdir(exist_ok=True)
tab=[line.split('|') for line in (stage/'register.txt').read_text().strip().splitlines()]
assert len(tab)==len(refs)==72
assert len(set(r[0] for r in refs))==len(set(r[-1] for r in refs))==72
with (folder/'Sources.csv').open('w',encoding='utf-8-sig',newline='') as f,(folder/'References.bib').open('w',encoding='utf-8') as bib:
    table=csv.writer(f)
    table.writerow(['ID','Paper relevance','Key','Title','Authors','Year','Source','URL','Reason for inclusion'])
    bib.write('% Round 1. Numbering follows the review. Years for arXiv records are first posting years.\n% UTF-8. Repository sources accessed on 14 December 2026.\n\n')
    for i,((k,a,s,t,y,w,u),(papers,note)) in enumerate(zip(refs,tab),1):
        table.writerow([i,papers,k,t,a.replace('|',', '),y,w,u,note])
        authors=a.replace('|',' and ').replace('OpenAI','{OpenAI}')
        extra='  howpublished = {'+w+'},\n'
        if w.startswith('arXiv '):
            extra='  archivePrefix = {arXiv},\n  eprint = {'+w[6:]+'},\n'
        if u.startswith('https://doi.org/'):extra+='  doi = {'+u[16:]+'},\n'
        bib.write('%% [%d]\n@misc{%s,\n  author = {%s},\n  title = {{%s}},\n  year = {%d},\n%s  url = {%s}\n}\n\n'%(i,k,authors,t,y,extra,u))
