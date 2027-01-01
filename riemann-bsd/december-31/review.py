"""Summarize candidate reports. Store only normalized shapes for line matches."""
import json, sys
from pathlib import Path
from collections import Counter
import compare as m
src=Path(sys.argv[1])
r=lambda name: json.loads((src/name).read_text())
hits=r('hits.json')
local=r('local.json')
base=r('baseline.json')
dec=r('declarations.json')
seen={(i['type'],i['digest']) for i in base}
def normal(h):
    return tuple(m.normalize('\n'.join(h[-1]))[2])
print('Number of 8-line hits',len(hits),'in files',len({h[1] for h in hits}))
for s,total in Counter(normal(h) for h in hits).most_common(): print(total,' '.join(s))
print('Shape, already present in prior snapshot, count')
for k,v in sorted(Counter((s['type'],(s['type'],s['digest']) in seen) for s in dec).items()):print(*k,v)
lookup={p:paths for paths in local.values() for p in paths}
seen_exactness=set()
for v in local.values():
    for path in v:
        if Path(path).parent==Path('experiments/bsd-exactness'): seen_exactness.add(path)
print('Supplement main modules',len(seen_exactness))
for item in dec:
    for row in item['local']:
        if seen_exactness.intersection(lookup[row[0]]):
            print('Exactness candidate',row)
for label in ['proof','full']:
    group=[s for s in dec if s['type']==label]
    print('Longest proof segment in',label,max(x['local'][0][-1] for x in group))
    print('Shared original declaration names in',label,sorted({u[3] for x in group for u in x['local'] for v in x['external'] if u[3]==v[3]}))
