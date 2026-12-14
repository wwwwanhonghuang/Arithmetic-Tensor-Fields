import json,runpy,csv,os
from pathlib import Path
stage=Path(__file__).resolve().parent
refs=runpy.run_path(str(stage.parents[1]/"preliminary"/"refs.py"))['refs']
shorts=['G. D. Forney Jr.','J.-Y. Cai and A. Govorov','M. Freedman, L. Lovász and A. Schrijver','A. Schrijver','S. X. Cui et al.','M. H. Freedman et al.','M. Buican and R. Radhakrishnan','V. Kliuchnikov, D. Maslov and M. Mosca','H. Casini, M. Huerta and J. A. Rosabal','O. Aharony, N. Seiberg and Y. Tachikawa','M. Baake and J. Sumner','M. M. Wolf and J. I. Cirac','G. Evenbly','M. Bruno et al.','M. P. Reisenberger and C. Rovelli','V. Bonzom et al.','A. Baratin et al.','S. Kiefer','T. Li, D. Precup and G. Rabusseau','D. Chiang and D. Riley','C. Lacroce et al.','N. Kashyap','A. Hamma, R. Ionicioiu and P. Zanardi','Q. Chen and E. R. Livine','P. Galashin and P. Pylyavskyy','N. Bao et al.','T. Lévy']
keys="ForneyGraphs CaiGovorov FreedmanGraph SchrijverRank CuiFlow FreedmanGalois BuicanGalois KliuchnikovSynthesis CasiniGauge AharonyLines BaakeSumner WolfCirac EvenblyGauge BrunoLimit ReisenbergerDiagram BonzomCritical BaratinMelonic KieferNotes LiAutomata ChiangRiley LacroceApprox KashyapTree HammaGroup ChenLivine GalashinIsing BaoCone LevyLoops".split()
def add(k,a,s,t,y,w,u=None):
    if not u: u='https://arxiv.org/abs/'+w;w='arXiv '+w
    refs.append((k,a,s,t,y,w,u))
for (identifier,t,y,a),short,k in zip(json.loads((stage/'meta.json').read_text()),shorts,keys,strict=True):
    a=a.replace('G. David Forney Jr','Forney, Jr., G. David').replace('L. Lovasz','László Lovász').replace('Thierry Levy','Thierry Lévy')
    add(k,a,short,t,y,identifier)
add('VranaFarkas','Péter Vrana|Máté Farkas','P. Vrana and M. Farkas','Homological codes and abelian anyons',2015,'1505.01001')
add('BlasiakCap','Jonah Blasiak|Thomas Church|Henry Cohn|Joshua A. Grochow|Eric Naslund|William F. Sawin|Chris Umans','J. Blasiak et al.','On cap sets and the group-theoretic approach to matrix multiplication',2016,'1605.06702')
add('HighamLin','Nicholas J. Higham|Lijing Lin','N. J. Higham and L. Lin','On pth roots of stochastic matrices',2011,'Linear Algebra Appl. 435','https://doi.org/10.1016/j.laa.2010.04.007')
add('GlaudellSynthesis','Andrew N. Glaudell|Neil J. Ross|John van de Wetering|Lia Yeh','A. N. Glaudell et al.','Exact Synthesis of Multiqutrit Clifford-Cyclotomic Circuits',2024,'2405.08136')
add('AmyCatalytic','M. Amy|M. Crawford|A. N. Glaudell|M. L. Macasieb|S. S. Mendelson|N. J. Ross','M. Amy et al.','Catalytic Embeddings of Quantum Circuits',2023,'2305.07720')
add('ChoiLatent','Myung Jin Choi|Vincent Y. F. Tan|Animashree Anandkumar|Alan S. Willsky','M. J. Choi et al.','Learning Latent Tree Graphical Models',2011,'JMLR 12','https://jmlr.org/papers/v12/choi11b.html')
add('HuangGFT','Wanhong Huang','W. Huang','Towards Group Field-Theoretical Linguistics: A Unified Framework for Integrating Linguistic, Sociological, and Cognitive Phenomena',2025,'PhilArchive draft','https://philarchive.org/archive/HUATGF')
add('HuangGrammar','Wanhong Huang','W. Huang','A Meta-Framework for Equivalence Proofs and Bidirectional Translation Between Dynamical Systems and Generative Grammars',2026,'Author manuscript','https://huang-wanhong.com/2026/12/11/a-meta-framework-for-equivalence-proofs-and-bidirectional-translation-between-dynamical-systems-and-generative-gram/')
add('HuangEvent','Wanhong Huang','W. Huang','Compressing Large Event Spacetimes into Generative Grammars: Weighted Two-Complex Induction, Re-Expansion Fidelity, and Grammar-Space Evolution',2026,'Author manuscript','https://huang-wanhong.com/2026/12/11/compressing-large-event-spacetimes-into-generative-grammars-weighted-two-complex-induction-re-expansion-fidelity-an/')
add('SekiMCFG','Hiroyuki Seki|Takashi Matsumura|Mamoru Fujii|Tadao Kasami','H. Seki et al.','On multiple context-free grammars',1991,'Theor. Comput. Sci. 88','https://doi.org/10.1016/0304-3975(91)90374-B')
add('GoodmanSemiring','Joshua Goodman','J. Goodman','Semiring Parsing',1999,'Comput. Linguist. 25','https://aclanthology.org/J99-4004/')
add('CohenPCFG','Shay B. Cohen|Giorgio Satta|Michael Collins','S. B. Cohen, G. Satta and M. Collins','Approximate PCFG Parsing Using Tensor Decomposition',2013,'NAACL','https://aclanthology.org/N13-1052/')
add('RabusseauTree','Guillaume Rabusseau|Borja Balle|Shay Cohen','G. Rabusseau, B. Balle and S. Cohen','Low-Rank Approximation of Weighted Tree Automata',2016,'PMLR 51','https://proceedings.mlr.press/v51/rabusseau16.html')
add('BakinovaGF','Ekaterina Bakinova|Artem Basharin|Igor Batmanov|Konstantin Lyubort|Alexander Okhotin|Elizaveta Sazhneva','E. Bakinova et al.','Formal languages over GF(2)',2022,'Inf. Comput. 283','https://doi.org/10.1016/j.ic.2020.104672')
add('HeerdtPID','Gerco van Heerdt|Clemens Kupke|Jurriaan Rot|Alexandra Silva','G. van Heerdt et al.','Learning Weighted Automata over Principal Ideal Domains',2020,'FoSSaCS','https://doi.org/10.1007/978-3-030-45231-5_31')
for i in [379,382]:add('Lean'+str(i),'OpenAI','OpenAI','Lean documentation for challenge family '+str(i),2026,'Repository scope note','https://github.com/openai/math/blob/main/lean/docs/'+str(i)+'.md')
add('RyanExact','Jack Ryan','J. Ryan','Exponential exact stabilizer rank and lower bounds for approximate stabilizer rank',2026,'Hexagon 2612.01669v1','https://hexagonmath.org/2612.01669v1')
add('JainComplexity','Rahul Jain|Zhaohui Wei|Penghui Yao|Shengyu Zhang','R. Jain et al.','Multipartite Quantum Correlation and Communication Complexities',2014,'1405.6015')
add('SutherlandChecks','Andrew V. Sutherland','A. V. Sutherland','Schanuel’s conjecture: verification status',2026,'MIT status page','https://math.mit.edu/~drew/schanuel/')
assert len(refs)==69
add('GoyenecheAME','Dardo Goyeneche|Daniel Alsina|José I. Latorre|Arnau Riera|Karol Życzkowski','D. Goyeneche et al.','Absolutely Maximally Entangled states, combinatorial designs and multi-unitary matrices',2015,'1506.08857')
add('HegerSearch','Tamás Héger|Balázs Patkós|Marcella Takáts','T. Héger, B. Patkós and M. Takáts','Search Problems in Vector Spaces',2013,'1309.6731')
add('LevyHolonomy','Thierry Lévy','T. Lévy','Two-dimensional Markovian holonomy fields',2008,'0804.2230')
