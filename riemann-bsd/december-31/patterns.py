"""Look for combinations in one file, including the key exactness supplement."""
import sys,re,subprocess as sp
from collections import defaultdict
import compare as m
from pathlib import Path
m.gitdir=str(Path(sys.argv[1]).resolve())
rules={
 'combined bound names':(rb'parity_combined|tail_103|selmer_iff|GreenTail|MeshTest|TightMesh|Ordinary389|ExactArea|Parity389|JointCriterion|Full389',),
 'Sha and Selmer thresholds':(rb'\b103\b',rb'\b107\b',rb'Selmer',rb'\b389\b'),
 'mesh factors':(rb'80\)?\^4',rb'16\^',rb'1/17|1/32'),
 'geometric tail':(rb'33/256',rb'17/16'),
 'auxiliary primes':(rb'\b971\b',rb'\b1553\b',rb'\b97\b',rb'\b389\b'),
 'distinctive shift':(rb'806/9',rb'cosh|sinh'),
 'arithmetic signatures':(rb'187022866628199982766488387|7834361575178698537|75931650028842677023019260789472201907809751649',),
}
rules={k:[re.compile(e,re.I) for e in es] for k,es in rules.items()}
def check(path,b):
    compact=b''.join(b.split())
    for name,pats in rules.items():
        data=b if name in ['Sha and Selmer thresholds','auxiliary primes'] else compact
        if all(r.search(data) for r in pats):print(name,path,sep='\t')
for folder in m.ROOTS:
    for f in sorted(Path(folder).rglob('*.lean')):
        check(str(f),f.read_bytes())
with sp.Popen(['git','--git-dir',m.gitdir,'cat-file','--batch'],stdin=sp.PIPE,stdout=sp.PIPE) as p:
    n=0
    for row in m.git('diff','--no-renames','--raw','--no-abbrev',m.BASE,m.HEAD).decode().splitlines():
        details,path=row.split('\t')
        if not path.endswith(('.lean','.md','.tex')):continue
        sha=details.split()[-2]
        p.stdin.write(sha.encode()+b'\n')
        p.stdin.flush()
        size=int(p.stdout.readline().split()[2])
        data=p.stdout.read(size)
        if p.stdout.read(1)!=b'\n':raise RuntimeError(path)
        n+=1
        check(path,data)
    p.stdin.close()
    if p.wait():raise RuntimeError('git cat-file')
    print('Scanned',n,'external paths')
