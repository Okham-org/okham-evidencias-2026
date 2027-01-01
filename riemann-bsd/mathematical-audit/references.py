"""Look for explicit attribution in the published tree. Requires Git and Poppler."""
from corpus import NEW, cat
from collections import Counter
import json
import lzma
import re
import subprocess as sp
import sys

# Four OKHAM record numbers and a published control cited in the arithmetic papers.
IDS = (b'25695067', b'25726753', b'25727719', b'25757383', b'25228539')
TERMS = (b'okham', b'teixeira', b'gaussian reconstruction', b'horizontal uniqueness',
         b'operational unification of gravity', b'on the relational foundations of physical reality')
NUM = re.compile(b'|'.join(IDS))

def inventory(git):
    data = sp.check_output(git+['ls-tree','-r','-z',NEW])
    files = {}
    for entry in data.split(bytes(1)):
        if not entry:
            continue
        meta,path = entry.split(b'\t',1)
        if meta.split()[1]!=b'blob':
            raise ValueError(path)
        files[path.decode()] = meta.split()[2].decode()
    return files

def read_document(name, data):
    if name.endswith('.pdf'):
        data=sp.check_output(['pdftotext','-enc','UTF-8','-','-'],input=data)
        data=b' '.join(data.split())
        if not data:
            raise ValueError('No PDF text in '+name)
    if name.endswith('.xz'):
        data=lzma.decompress(data)
    return name.encode().lower()+b'\n'+data.lower()

def scan(doc, name, matches, embedded):
    for term in TERMS:
        if term in doc:
            matches[term.decode()].append(name)
    if b'25' not in doc:
        return
    for hit in NUM.finditer(doc):
        key=hit[0].decode()
        if doc[hit.start()-1:hit.start()].isdigit() or doc[hit.end():hit.end()+1].isdigit():
            embedded[key]+=1
        elif name not in matches[key]:
            matches[key].append(name)

def main(path):
    git=['git','--no-replace-objects','--git-dir',path]
    files=inventory(git)
    found={s.decode():[] for s in TERMS + IDS}
    embedded=Counter()
    for name,data in cat(git,files):
        scan(read_document(name,data),name,found,embedded)
    if not any(n.endswith('/I/paper.tex') for n in found['25228539']):
        raise ValueError('Missing control DOI')
    return dict(commit=NEW,paths=len(files),distinct_objects=len(set(files.values())),
                pdf=sum(n.endswith('.pdf') for n in files),xz=sum(n.endswith('.xz') for n in files),
                embedded_numbers=embedded,paths_by_term=found)

if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]),ensure_ascii=False,indent=2))
