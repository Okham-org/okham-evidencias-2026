"""Re-use the project's independent checker on the two corpora, ignoring line breaks.
Run after compare.py, passing the same Git directory and output directory.
"""
from pathlib import Path
import tempfile, json, os, sys, subprocess as sp
from collections import Counter
import compare as m
src=Path('experiments/bsd-pendulum/independent-lean/audit/shapes.go')
m.gitdir=str(Path(sys.argv[1]).resolve())
base=Path(sys.argv[2])
local=json.loads((base/'local.json').read_text())
paths=[]
totals=Counter()
proofs={}
declarations={}
matches={}
with tempfile.TemporaryDirectory() as td:
    root=Path(td)
    exe=root/'shapes'
    sp.run(['go','build','-o',exe,src],env={**os.environ,'GOCACHE':str(root/'cache'),'GOPROXY':'off','GOMAXPROCS':'4'},check=True)
    with (root/'files').open('w') as f:
        for sha,variants in local.items():
            name=variants[0]
            paths.append(name)
            print('R',name,name,sha,sep='\t',file=f)
        if len(sys.argv)>3 and sys.argv[3]=='baseline':
            for row in m.git('ls-tree','-r',m.BASE,'--','lean').decode().splitlines():
                info,path=row.split('\t')
                if not path.endswith('.lean'): continue
                sha=info.split()[-1]
                paths.append(path)
                print('A',Path(m.gitdir).parent/path,path,sha,sep='\t',file=f)
        else:
            with sp.Popen(['git','--git-dir',m.gitdir,'cat-file','--batch'],stdin=sp.PIPE,stdout=sp.PIPE) as p:
                for row in m.git('diff','--no-renames','--raw','--no-abbrev',m.BASE,m.HEAD).decode().splitlines():
                    info,path=row.split('\t')
                    if not path.endswith('.lean'): continue
                    sha=info.split()[-2]
                    tmp=root/sha
                    if not tmp.exists():
                        p.stdin.write(sha.encode()+b'\n')
                        p.stdin.flush()
                        n=int(p.stdout.readline().split()[2])
                        tmp.write_bytes(p.stdout.read(n))
                        if p.stdout.read(1)!=b'\n': raise RuntimeError(path)
                    paths.append(path)
                    print('A',tmp,path,sha,sep='\t',file=f)
                p.stdin.close()
                if p.wait():raise RuntimeError('git cat-file')
    with (root/'files').open() as f, (root/'log').open('w') as log:
        sp.run([exe],stdin=f,stdout=log,check=True)
    def rows():
        with (root/'log').open() as f:
            for line in f:
                g,i,a,z,name,n,k,h,p=line.rstrip('\n').split('\t')
                yield g,(paths[int(i)],int(a),int(z),name,int(n),int(k)),h,p
    for g,data,h,p in rows():
        totals[g]+=1
        if g=='R':
            declarations.setdefault(h,[]).append(data)
            proofs.setdefault(p,[]).append(data)
    for g,data,h,p in rows():
        if g!='A':continue
        for mode,db,key in [('full',declarations,h),('proof',proofs,p)]:
            if key in db and (mode=='full' or data[-1]>=16):
                matches.setdefault((mode,key),{'type':mode,'digest':key,'local':sorted(db[key]),'external':[]})['external'].append(data)
result=[]
for _,k in sorted(matches.items()):
    k['external'].sort()
    result.append(k)
(base/('baseline.json' if len(sys.argv)>3 and sys.argv[3]=='baseline' else 'declarations.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False))
print('Extracted candidates:',totals)
print('Distinct shared signatures:',Counter(i['type'] for i in result))
for k in sorted(result,key=lambda r:-r['local'][0][-1]):
    print(k['type'],k['local'][0],k['external'][0],len(k['external']))
