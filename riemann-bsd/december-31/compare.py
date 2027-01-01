"""Run in METAMATICAS on Ubuntu. python3 compare.py GIT_DIR OUTPUT_FOLDER [workers]"""
from pathlib import Path
import hashlib, json, re, subprocess as sp, sys, multiprocessing as mp
from collections import defaultdict, Counter

BASE='0364b3e06d1c3b91010358658966a9ae79491f15'
HEAD='a2bbc6fd79ca59f967fa6599169d1e688ca75185'
ROOTS=['experiments/bsd-independent','experiments/bsd-exactness','experiments/bsd-balance',
       'experiments/bsd-pendulum','papers/horizontal-uniqueness-v0.5/lean',
       'papers/pendulum-readout-v0.4/sources','papers/relational-change-v0.25-public/source']
KEEP=set("""theorem def lemma example noncomputable private abbrev variable variables section
class instance structure by exact calc with where in if then else have let show do match
simp simp_all only rw rwa rfl intro intros rintro apply exact_mod_cast norm_cast push_cast
unfold funext ext field_simp ring ring_nf linarith nlinarith contrapose decide
positivity gcongr constructor cases rcases obtain refine specialize change
induction congr congrArg norm_num omega simpa using from suffices sorry aesop
fun at repeat first try trace skip substs subst left right all_goals any_goals
by_cases by_contra contradiction assumption use choose convert generalize
ℝ ℂ ℕ ℤ ℚ ∑ ∏""".split())
WORD=re.compile(r"[^\W\d][\w'₀-₉]*")
CMT=re.compile(r'/-.*?-/|--[^\n]*',re.S)
SKIP=('import ', 'public import ', 'open ', 'namespace ', 'end ', 'set_option ', '#')
MARKS=[b'okham', b'alejandro teixeira',b'25727719',b'25726753',b'25757383',
       b'187022866628199982766488387',b'7834361575178698537',
       b'13873401350153901058456831278227516194281947968329278601328125210868580924850907',
       b'13862503244035675567560353359126083633113903414216756725377044148689304873133571',
       b'75931650028842677023019260789472201907809751649',b'weighted_probe',b'Full389',
       b'Gaussian reconstruction of central orders',b'exchange_orders',b'degree_balance_combined',
       b'shift_residual',b'389a1',b'Three89',b'389.a1',b'97, 971, 1553']
marks=re.compile(b'|'.join(map(re.escape,MARKS)),re.I)
W=8
def mask(m):
    s=m[0]
    return s if s in KEEP else '_'
def normalize(text):
    rows=CMT.sub('',text).splitlines()
    raw=[x for s in rows if (x:=s.strip()) and not x.startswith(SKIP)]
    exact=[''.join(x.split()) for x in raw]
    shape=[''.join(WORD.sub(mask,x).split()) for x in raw]
    return raw,exact,shape
def windows(lines):
    return zip(*(lines[i:] for i in range(W)))
def git(*args):
    return sp.check_output(['git','--git-dir',gitdir,*args])
def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def compare(group):
    counts=Counter()
    hits=[]
    signatures=[]
    with sp.Popen(['git','--git-dir',gitdir,'cat-file','--batch'],stdin=sp.PIPE,stdout=sp.PIPE) as p:
        for path,sha in group:
            p.stdin.write(sha.encode()+b'\n')
            p.stdin.flush()
            size=int(p.stdout.readline().split()[2])
            b=p.stdout.read(size)
            if p.stdout.read(1)!=b'\n': raise RuntimeError(path)
            counts['paths']+=1
            if sha in ours:
                assert Path(ours[sha][0]).read_bytes()==b
                counts['exact_files']+=1
                hits.append(['file',path,ours[sha]])
            for hit in set(x[0].lower() for x in marks.finditer(b)):
                signatures.append((hit.decode(),path))
            if not path.endswith('.lean'): continue
            counts['lean_files']+=1
            raw,exact,shape=normalize(b.decode())
            counts['lean_source_bytes']+=size
            for typ,lines in enumerate([exact,shape]):
                ix=indexes[typ]
                for n,key in enumerate(windows(lines)):
                    if key not in ix: continue
                    label=['exact_block','masked_block'][typ]
                    counts[label]+=1
                    hits.append([label,path,n+1,ix[key][:5],raw[n:n+W]])
        p.stdin.close()
        if p.wait(): raise RuntimeError('git cat-file failed')
    return counts,hits,signatures
if __name__=='__main__':
    gitdir=str(Path(sys.argv[1]).resolve())
    out=Path(sys.argv[2])
    out.mkdir(exist_ok=True,parents=True)
    jobs=int(sys.argv[3]) if len(sys.argv)>3 else 4
    ours=defaultdict(list)
    for root in ROOTS:
        files=sorted(Path(root).rglob('*.lean'))
        if not files: raise RuntimeError(root)
        for f in files:
            ours[blob(f.read_bytes())].append(str(f))
    (out/'local.json').write_text(json.dumps(ours,indent=2,sort_keys=True))
    indexes=[defaultdict(list),defaultdict(list)]
    for sha,paths in ours.items():
        raw,exact,shape=normalize(Path(paths[0]).read_text())
        for data,ix in zip((exact,shape),indexes):
            for i,key in enumerate(windows(data)):
                ix[key].append([paths[0],i+1])
    sample=Path('experiments/bsd-pendulum/independent-lean/Hankel.lean').read_text()
    renamed=sample.replace('exchange_orders','alternativeName').replace('row','renamedRow')
    assert normalize(renamed)[2]==normalize(sample)[2]
    assert normalize(renamed)[1]!=normalize(sample)[1]
    assert any(k in indexes[1] for k in windows(normalize(renamed)[2]))
    paths=[]
    status=Counter()
    for line in git('diff','--no-renames','--raw','--no-abbrev',BASE,HEAD).decode().splitlines():
        details,path=line.split('\t')
        sha,flag=details.split()[-2:]
        status[flag]+=1
        if path.endswith(('.lean','.tex','.md')): paths.append((path,sha))
    stats=Counter({k:0 for k in ('exact_files','exact_block','masked_block')})
    hits=[]
    signatures=[]
    with mp.get_context('fork').Pool(jobs) as pool:
        for count,h,s in pool.imap_unordered(compare,[paths[i::jobs] for i in range(jobs)]):
            stats.update(count)
            hits+=h
            signatures+=s
    (out/'hits.json').write_text(json.dumps(sorted(hits),indent=2,ensure_ascii=False))
    (out/'markers.json').write_text(json.dumps(sorted(signatures),indent=2))
    result=dict(base=BASE,head=HEAD,status=status,local_paths=sum(map(len,ours.values())),
        local_distinct=len(ours),exact_windows=len(indexes[0]),masked_windows=len(indexes[1]),
        changed=stats,marker_files=Counter(k for k,v in sorted(signatures)))
    print(json.dumps(result,indent=2))
