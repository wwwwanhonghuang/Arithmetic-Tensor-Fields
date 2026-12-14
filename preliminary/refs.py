# Alternate authors are separated with a vertical bar. Each item points to the version cited.
base='https://github.com/openai/math/blob/main/preprints/'
refs=[]
def add(key,authors,short,title,year,source):
    if source.startswith('OAI/'):
        where='OpenAI Math'
        url=base+source[4:]+'/README.md'
    elif source.startswith('Hexagon/'):
        where=source.replace('/', ' ')
        url='https://hexagonmath.org/'+source[8:]
    else:
        where='arXiv '+source
        url='https://arxiv.org/abs/'+source
    refs.append((key,authors,short,title,year,where,url))
add('OAIeuclidean','OpenAI','OpenAI','Euclidean geometry in the asymptotic spectrum of tensors',2026,'OAI/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026')
add('OAIarithmetic','OpenAI','OpenAI','Arithmetic tensor geometry',2026,'OAI/Arithmetic-tensor-geometry-December-11-2026')
add('OAIadelic','OpenAI','OpenAI','Adelic comparison for tensors and Hodge filtrations',2026,'OAI/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026')
add('LuDing','Yimin Lu|Xuzhihan Ding','Y. Lu and X. Ding','An exponential lower bound on the approximate stabilizer rank of T-state powers',2026,'Hexagon/2612.01599v1')
add('Labib','Farrokh Labib','F. Labib','Exponential lower bounds on approximate stabilizer rank from planar tensor stability',2026,'Hexagon/2612.01650v1')
add('GubserEtAl','Steven S. Gubser|Matthew Heydeman|Christian Jepsen|Sarthak Parikh|Ingmar Saberi|Bogdan Stoica|Brian Trundy','S. S. Gubser et al.','Signs of the time: Melonic theories over diverse number systems',2017,'1707.01087')
add('HeydemanEtAl','Matthew Heydeman|Matilde Marcolli|Ingmar Saberi|Bogdan Stoica','M. Heydeman et al.','Tensor networks, p-adic fields, and algebraic curves: arithmetic and the AdS3/CFT2 correspondence',2016,'1605.07639')
add('HungEtAl','Ling-Yan Hung|Wei Li|Charles M. Melby-Thompson','L.-Y. Hung, W. Li and C. M. Melby-Thompson','p-adic CFT is a holographic tensor network',2019,'1902.01411')
add('GarciaIslas','J. Manuel Garcia-Islas','J. M. Garcia-Islas','Spin Foam Models of n-dimensional Quantum Gravity and Non-Archimedean and Non-Commutative Formulations',2004,'gr-qc/0401058')
add('GilmerMasbaum','Patrick M. Gilmer|Gregor Masbaum','P. M. Gilmer and G. Masbaum','Integral Lattices in TQFT',2004,'math/0411029')
add('HiranoEtAl','Hikaru Hirano|Junhyeong Kim|Masanori Morishita','H. Hirano, J. Kim and M. Morishita','On arithmetic Dijkgraaf-Witten theory',2021,'2106.02308')
add('ChungEtAl','Hee-Joong Chung|Dohyeong Kim|Minhyong Kim|Jeehoon Park|Hwajong Yoo','H.-J. Chung et al.','Entanglement entropies in the abelian arithmetic Chern-Simons theory',2023,'2312.17138')
add('SaltonEtAl','Grant Salton|Brian Swingle|Michael Walter','G. Salton, B. Swingle and M. Walter','Entanglement from Topology in Chern-Simons Theory',2016,'1611.01516')
add('BahrDittrichRyan','Benjamin Bahr|Bianca Dittrich|James P. Ryan','B. Bahr, B. Dittrich and J. P. Ryan','Spin foam models with finite groups',2011,'1103.6264')
add('BahrHolonomy','Benjamin Bahr|Bianca Dittrich|Frank Hellmann|Wojciech Kaminski','B. Bahr et al.','Holonomy Spin Foam Models: Definition and Coarse Graining',2012,'1208.3388')
add('DittrichMizeraSteinhaus','Bianca Dittrich|Sebastian Mizera|Sebastian Steinhaus','B. Dittrich, S. Mizera and S. Steinhaus','Decorated tensor network renormalization for lattice gauge theories and spin foam models',2014,'1409.2407')
add('OritiRyanThurigen','Daniele Oriti|James P. Ryan|Johannes Thürigen','D. Oriti, J. P. Ryan and J. Thürigen','Group field theories for all loop quantum gravity',2014,'1409.3150')
add('ColafranceschiOriti','Eugenia Colafranceschi|Daniele Oriti','E. Colafranceschi and D. Oriti','Quantum gravity states, entanglement graphs and second-quantized tensor networks',2020,'2012.12622')
add('ChircoEtAl','Goffredo Chirco|Alex Goeßmann|Daniele Oriti|Mingyi Zhang','G. Chirco et al.','Group Field Theory and Holographic Tensor Networks: Dynamical Corrections to the Ryu-Takayanagi formula',2019,'1903.07344')
add('DittrichConsistency','Bianca Dittrich','B. Dittrich','From the discrete to the continuous - towards a cylindrically consistent dynamics',2012,'1205.6127')
add('BahrRenormalization','Benjamin Bahr','B. Bahr','On background-independent renormalization of spin foam models',2014,'1407.7746')
add('MarchettiWilsonEwing','Luca Marchetti|Edward Wilson-Ewing','L. Marchetti and E. Wilson-Ewing','Relational Observables in Group Field Theory',2024,'2412.14622')
if __name__=='__main__':
    from pathlib import Path
    Path('build').mkdir(exist_ok=True)
    with open('build/arithmetic_tensor_fields.bib','w') as f:
        f.write('% The 22 cited preprints, in reference order. Years refer to the cited repositories.\n% The project makes no claim that all preprints have been formally verified.\n\n')
        for i,(key,authors,short,title,year,where,url) in enumerate(refs,1):
            names=authors.replace('|',' and ').replace('OpenAI','{OpenAI}').replace('ü',r'{\"u}').replace('ß',r'{\ss}')
            if where.startswith('arXiv'):
                meta='  archivePrefix = {arXiv},\n  eprint = {'+where[6:]+'},'
            else:
                meta='  howpublished = {'+where+' preprint},'
            tt=title.replace('AdS3/CFT2','AdS$_3$/CFT$_2$')
            f.write('%% [%d]\n@misc{%s,\n  author = {%s},\n  title = {{%s}},\n  year = {%d},\n%s\n  url = {%s}\n}\n'%(i,key,names,tt,year,meta,url))
