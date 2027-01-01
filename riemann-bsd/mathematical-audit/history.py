"""Recreate the source and date tables from Git plus archived API fields."""
import argparse, csv, datetime as dt, hashlib, json, os, re, subprocess as sp
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('repo',type=Path,help='Git directory containing the complete history up to a2bbc6f')
parser.add_argument('output',type=Path)
opts=parser.parse_args()
out=opts.output
out.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,TZ='UTC',LC_ALL='C',GIT_NO_LAZY_FETCH='1',GIT_NO_REPLACE_OBJECTS='1')
cmd=['git','--git-dir='+str(opts.repo.resolve())]
url='https://github.com/openai/math'
def git(*args):
    return sp.check_output(cmd+list(args),env=env)
def text(*args):
    return git(*args).decode().strip()
def date(ts,local=False):
    if not ts: return ''
    utc=dt.datetime.fromisoformat(ts).astimezone(dt.timezone.utc)
    if local: return utc.astimezone(ZoneInfo('Europe/Madrid')).isoformat()
    return utc.isoformat().replace('+00:00','Z')
def save(file,headers,rows):
    with (out/file).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(headers.split())
        w.writerows(rows)
def stored(object_id,kind='blob'):
    data=git('cat-file',kind,object_id)
    chk=hashlib.sha1(f'{kind} {len(data)}\0'.encode()+data).hexdigest()
    assert chk==object_id,object_id
    return data

pr=json.loads((folder/'pr.json').read_text())
api=json.loads((folder/'github.json').read_text())
for i in [1,11,12]: assert pr[i-1]==api['PR'+str(i)]
head=pr[-1]['head_sha']
last=pr[-1]['merge_commit_sha']
base=pr[-1]['base_sha']
assert text('rev-parse','--is-shallow-repository')=='false'
assert last=='a2bbc6fd79ca59f967fa6599169d1e688ca75185'
revs={}
for line in text('log','--format=%H%x09%aI%x09%cI%x09%P%x09%T',last).splitlines():
    sha,a,c,parents,tree=line.split('\t')
    stored(sha,'commit')
    revs[sha]=(date(a),date(c),parents.split(),tree)
assert len(revs)==25
start=pr[0]['base_sha']
assert not revs[start][2]
when={start:('','','','','','')}
events=[]
diffs={}
for row in pr:
    h,m,b=(row[x] for x in ('head_sha','merge_commit_sha','base_sha'))
    assert row['commits']==1 and revs[h][2]==[b] and revs[m][2]==[b,h]
    assert revs[h][3]==revs[m][3],m
    opened,merged=row['created_at'],row['merged_at']
    when[h]=(row['number'],opened,merged,m,revs[m][1],row['display_url'])
    split=git('diff-tree','--no-renames','--name-status','-r','-z',b,h).decode().split(chr(0))
    changes=dict(zip(split[1::2],split[:-1:2],strict=True))
    hist=Counter(st for path,st in changes.items() if path.endswith('.lean'))
    events.append([row['number'],h,revs[h][0],revs[h][1],opened,date(opened,True),m,revs[m][1],merged,date(merged,True),hist['A'],hist['M'],hist['D'],row['display_url'],url+'/commit/'+h])
    if row['number']==12: diffs=changes
save('pr.tsv','pr sha author_utc commit_utc opened_utc opened_madrid merge_sha merge_commit_utc merged_utc merged_madrid lean_added lean_modified lean_removed pr_url commit_url',events)
# Sorted paths. Do not execute code from these files.
leanpaths=sorted(p for p,st in diffs.items() if p.endswith('.lean') and st!='D')
assert len(leanpaths)==93330
pattern=re.compile(rb'(?:19|20)[0-9]{2}[-/.][0-9]{2}[-/.][0-9]{2}|(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]')
matches=[]
with sp.Popen(cmd+['cat-file','--batch'],env=env,stdin=sp.PIPE,stdout=sp.PIPE) as proc:
    for p in leanpaths:
        proc.stdin.write((head+':'+p+'\n').encode())
        proc.stdin.flush()
        oid,kind,n=proc.stdout.readline().strip().split()
        assert kind==b'blob'
        body=proc.stdout.read(int(n))
        assert proc.stdout.read(1)==b'\n' and len(body)==int(n)
        if b'19' in body or b'20' in body or b':' in body:
            for hit in pattern.finditer(body):
                line=body.count(b'\n',0,hit.start())+1
                matches.append([p,oid.decode(),line,hit.group().decode(),f'{url}/blob/{head}/{p}#L{line}'])
    proc.stdin.close()
    assert proc.wait()==0
save('timestamps.tsv','path blob line pattern url',matches)
print('Matches',len(matches),'in',len(set(r[0] for r in matches)),'of',len(leanpaths),'Lean paths in PR #12', flush=True)
cases=[]
for number,name in [(362,'VlasovMaxwell'),(363,'BoltzmannNonuniqueness'),(365,'Conductivity'),(376,'ForcedNavierStokesComputation'),(387,'StrongBSD'),(388,'NavierStokesStableBlowup'),(389,'HeckeRiemannHypothesis'),(390,'CauchyHorizonBranching'),(390,'StableNakedSingularities'),(390,'VacuumWaveFocusing'),(391,'NewtonianHaltingProbability'),(391,'ThreeBodySymplecticApproximation'),(391,'NewtonianEscapeThreshold'),(391,'NewtonianSemiclassicalEscape'),(391,'NewtonianEntanglement')]:
    conf=json.loads(git('show',last+':lean/ComparatorChallenges/'+name+'.json'))
    for src,kind in [('challenge_module','statement'),('solution_module','solution module')]:
        cases.append((number,kind,'lean/'+conf[src].replace('.','/')+'.lean',[s.split('.')[-1] for s in conf['theorem_names']]))
newton='lean/OAI/MathematicalPhysics/NewtonianGravity/Three'
hankel='lean/OAI/NumberTheory/Langlands/WeightMonodromy/HighDigits/Hankel/'
for label,key in [('/CI/Main','contract'),('/Prony/Result','decode_stable'),('/TerminalSpec','Terminal'),('/Encounter','Spec.digital'),('','encounter')]:
    cases.append((391,'internal',newton+label+'.lean',[key]))
for file,symbols in [('Track',['run','run_comm','rigid']),('Recovery',['recovery'])]:
    cases.append((389,'internal',hankel+file+'.lean',symbols))
cases.append((387,'internal','lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Exact.lean',['valueE']))
cases.append((387,'internal','lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Heights.lean',['regulatorE']))
rows=[]
for number,kind,path,symbols in cases:
    commits=text('log','--no-merges','--format=%H',last,'--',path).splitlines()
    assert len(commits)==1,(path,commits)
    sha=commits[0]
    oid=text('rev-parse',sha+':'+path)
    assert text('rev-parse',last+':'+path)==oid
    if path in api['comprobaciones_blob']: assert api['comprobaciones_blob'][path]==[oid,oid]
    raw=stored(oid)
    lines=raw.decode().splitlines()
    src=[]
    for symbol in symbols:
        found=[n for n,s in enumerate(lines,1) if re.search(r'\b(?:theorem|lemma|structure|def)\s+'+re.escape(symbol)+r'\b',s)]
        assert len(found)==1,(path,symbol,found)
        src.append(found[0])
    rows.append([number,kind,path,','.join(symbols),','.join(map(str,src)),oid,hashlib.sha256(raw).hexdigest(),len(pattern.findall(raw)),sha,*revs[sha][:2],*when[sha],url+'/commit/'+sha,f'{url}/blob/{sha}/{path}#L{src[0]}'])
assert set(api['comprobaciones_blob']) <= set(row[2] for row in rows)
save('lean.tsv','family role path symbols lines blob sha256 timestamp_hits first_commit author_utc commit_utc pr opened_utc merged_utc merge_sha merge_commit_utc pr_url commit_url source_url',rows)
pdfs=[]
api_pdf=dict(api['pdfs'])
paths=[(head,p) for p in sorted(diffs) if p.endswith('/paper.pdf') and diffs[p]=='A']
paths.extend((pr[10]['head_sha'],p) for p in api_pdf if 'December-25-2026' in p)
assert len(paths)==58
for sha,p in paths:
    oid=text('rev-parse',sha+':'+p)
    if p in api_pdf: assert api_pdf[p]==oid
    raw=stored(oid)
    info=sp.run(['pdfinfo','-isodates','-'],input=raw,stdout=sp.PIPE,env=env,check=True)
    fields={s.partition(':')[0]:s.partition(':')[2].strip() for s in info.stdout.decode(errors='replace').splitlines()}
    pdfs.append([when[sha][0],p,oid,hashlib.sha256(raw).hexdigest(),fields.get('Pages',''),fields.get('CreationDate',''),fields.get('ModDate',''),fields.get('Producer',''),revs[sha][1],f'{url}/blob/{sha}/{p}'])
save('pdf.tsv','pr path blob sha256 pages pdf_creation pdf_modification producer commit_utc url',pdfs)
print('Git',len(revs),'PR',len(events),'Lean',len(rows),'PDF',len(pdfs),'checked')
print(Counter(r[5] for r in pdfs))
