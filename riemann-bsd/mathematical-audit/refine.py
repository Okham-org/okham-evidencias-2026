"""Revisit every candidate using stricter lexical and line-distance controls."""
from corpus import HERE, NEW, NUM, archive, values
from collections import Counter
import json
import subprocess
import sys

def sites(raw):
    # This is still a lexical test, not a parser for terms or block comments.
    out = []
    for line_no, line in enumerate(raw.splitlines(),1):
        line = line.partition(b'--')[0]
        for m in NUM.finditer(line):
            if line[:m.start()].rstrip().endswith(b'^'):
                continue
            for q in values(m[0]):
                out.append((line_no, str(q)))
    return out

def within(rows, common):
    points=[(i,x) for i,x in rows if x in common]
    best=0
    location=None
    for start in sorted({i for i,_ in points}):
        count=len({x for i,x in points if start <= i < start+10})
        if count>best:
            best,location=count,start
    return [best,location]

def review(z,repo,index,entry):
    # A hit must remain among the original candidates. This pass only removes.
    name=entry['external']
    src=subprocess.check_output(['git','--no-replace-objects','--git-dir',repo,'show',NEW+':'+name])
    left=sites(z.read(entry['local'][0]))
    right=sites(src)
    shared={x for _,x in left}&{x for _,x in right}&set(entry['values'])
    return dict(candidate=index,changed=entry['changed'],shared=sorted(shared),
                local_window=within(left,shared),external_window=within(right,shared))

def main(repo):
    data=json.loads((HERE/'numeric.json').read_text())
    with archive() as z:
        rows=[review(z,repo,i,e) for i,e in enumerate(data['candidates'])]
    return dict(by_size=dict(sorted(Counter(len(x['shared']) for x in rows).items())),
                retained=[x['candidate'] for x in rows if len(x['shared'])>=3],
                four_or_more=[x['candidate'] for x in rows if len(x['shared'])>=4],
                rows=rows)

if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]),indent=2))
