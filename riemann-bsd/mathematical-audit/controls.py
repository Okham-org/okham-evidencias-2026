"""Public checks using the archived OKHAM inputs. Only the Python standard library is needed."""
from collections import defaultdict
import csv
from datetime import datetime
import hashlib
from itertools import product
import json
from zoneinfo import ZoneInfo
from corpus import HERE, archive, digest

def check(ok,reason):
    if not ok:
        raise ValueError(reason)

def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def source_checks():
    with archive() as z:
        records={}
        for path in z.namelist():
            if path.endswith('.lean'):
                data=z.read(path)
                records[digest(data)]=hashlib.sha256(data).hexdigest()
    rows=read('okham.tsv')
    check(len(rows)==29,'sample size')
    for row in rows:
        check(records[row['git_blob']]==row['sha256'],row['module'])

def dates():
    data=json.loads((HERE.parent/'december-31/results/activity.json').read_text())
    push={ev['after']:datetime.fromisoformat(ev['pushedAt'])
          for group in data for ev in group['events'] if ev['after']}
    last=json.loads((HERE/'pr.json').read_text())[-1]
    supplement=next(x for x in read('okham.tsv') if x['module']=='ShaSide')
    start=push[supplement['source_url'].split('/blob/')[1].split('/')[0]]
    branch=push[last['head_sha']]
    merge=datetime.fromisoformat(last['merged_at'])
    check(merge==push[last['merge_commit_sha']],'PR12 merge')
    check((branch-start).total_seconds()==1424 and (merge-start).total_seconds()==1538,'event gaps')
    git=datetime.fromisoformat(read('pr.tsv')[-1]['commit_utc'])
    check((git-datetime.fromisoformat(supplement['commit_utc'])).total_seconds()==232,'Git gap')
    rows=read('events.tsv')
    check(len(rows)==43,'event count')
    for row in rows:
        t=datetime.fromisoformat(row['utc'])
        check(t.astimezone(ZoneInfo('Europe/Madrid')).isoformat()==row['madrid'],'Madrid time')
        check((t-branch).total_seconds()==float(row['seconds_from_pr12_branch']),row['event'])

def classify(pairs):
    answers=defaultdict(set)
    for x,y in pairs:
        answers[x].add(y)
    return dict(inputs=len(pairs),reachable=len(answers),
                ambiguous=sum(len(s)>1 for s in answers.values()),
                answers={str(k):sorted(v) for k,v in answers.items()})

def finite():
    streams=[]
    tables=list(product((0,1),repeat=2))
    for f,h,s in product(tables,tables,(0,1)):
        stream=''
        for _ in range(4):
            stream+=str(h[s])
            s=f[s]
        streams.append(stream)
    binary={str(k):classify([(int(t[:k],2),int(t[1:k+1],2)) for t in streams])
            for k in (1,2,3)}
    cases=list(product((0,1),repeat=2))
    tide=[classify([(c,c^b) for c,b in cases]),classify([(2*c+b,c^b) for c,b in cases])]
    check(dict(binary=binary,tidal=tide)==json.loads((HERE/'finite.json').read_text()),'finite control')

if __name__=='__main__':
    source_checks()
    dates()
    finite()
    print('PASS 29 OKHAM sources, 43 timestamp conversions, three intervals and finite controls')
