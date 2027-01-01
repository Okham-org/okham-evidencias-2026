"""Look for common 24-token sequences (TeX) and 14-word prose runs.
No external source text is written to the report. Locations are one-based.
"""
from pathlib import Path
import sys,zipfile,re,collections,json
import compare as m
m.gitdir=sys.argv[1]
def documents():
    for path in sorted((Path(__file__).resolve().parents[1]/'papers').glob('*_Sources.zip')):
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                if name.endswith('.tex'):
                    yield path.name+'/'+name,z.read(name).decode()
    path=Path('papers/relational-change-v0.25-public/source/On_the_Relational_Foundations_of_Physical_Reality.tex')
    yield str(path),path.read_text()
rx=re.compile(r'\\[a-zA-Z@]+|[a-zA-Z]+|\d+|[^\s]')
prose=re.compile(r"[a-zA-Z]+|[\\{}^_=$]")
def runs(s):
    s=re.sub(r'(?<!\\)%[^\n]*','',s)
    for typ,rule,k in [('tex',rx,24),('prose',prose,14)]:
        q=collections.deque(maxlen=k)
        for number,line in enumerate(s.splitlines(),1):
            if not line.strip(): q.clear()
            for word in rule.findall(line):
                if typ=='prose' and not word.isalpha():
                    q.clear()
                    continue
                q.append((word.lower(),number))
                if len(q)==k:
                    yield typ,tuple(x for x,n in q),q[0][1]
index={}
local=0
for name,s in documents():
    local+=1
    for typ,key,n in runs(s):
        index.setdefault(key,(name,n))
matches=collections.defaultdict(dict)
ntex=0
for path in m.git('diff','--name-only',m.BASE,m.HEAD).decode().splitlines():
    if not path.endswith('.tex'):continue
    ntex+=1
    for typ,key,n in runs(m.git('show',m.HEAD+':'+path).decode()):
        if key in index:
            source,no=index[key]
            row=matches[(typ,source,path)]
            if not row:
                row.update(first_local=no,first_external=n,count=0)
            row['count']+=1
            row['lo']=min(row.get('lo',no),no)
            row['hi']=max(row.get('hi',no),no)
print(json.dumps(dict(local=local,external=ntex,distinct_keys=len(index),
   hits=[[k,v] for k,v in sorted(matches.items())]),indent=2))
