"""Public comparison of file contents and exact rational magnitudes."""
from collections import defaultdict
from fractions import Fraction
import hashlib, json, re, sys, tempfile, zipfile
import subprocess as sp
from pathlib import Path
HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / 'december-31/downloads/Comparison-inputs.zip'
OLD = '0364b3e06d1c3b91010358658966a9ae79491f15'
NEW = 'a2bbc6fd79ca59f967fa6599169d1e688ca75185'
START = re.compile(rb'[0-9](?:\.[0-9]{2}|[ \t]{0,3}/[ \t]{0,3}[0-9])')
NUM = re.compile(rb'(?<![.0-9])([0-9]{1,9})(?:\.([0-9]{2,18})|[ \t]{0,3}/[ \t]{0,3}([0-9]{1,9}))(?![.0-9])')

def values(data):
    if not START.search(data):
        return set()
    result = set()
    for a, digits, den in NUM.findall(data):
        if digits:
            q = Fraction(int(a + digits), 10 ** len(digits))
        elif int(den):
            q = Fraction(int(a), int(den))
        else:
            continue
        if q.denominator >= 25:
            result.add(q)
    return result

def archive():
    if hashlib.sha256(ARCHIVE.read_bytes()).hexdigest() != 'f6dd69d213b6602f6e564cc10b5801bb50eeb3e04d2a89229bc4b17774000df4':
        raise ValueError('Unexpected public input ZIP')
    return zipfile.ZipFile(ARCHIVE)

def local():
    contents, refs, lookup = {}, defaultdict(list), defaultdict(set)
    with archive() as z:
        for name in sorted(p for p in z.namelist() if p.endswith('.lean')):
            data = z.read(name)
            obj = digest(data)
            refs[obj].append(name)
            if obj not in contents:
                contents[obj] = data
                for v in values(data):
                    lookup[v].add(obj)
    return contents,refs,lookup

def tree(GIT, cut):
    manifest = sp.check_output(GIT+['ls-tree','-r','-z',cut,'--','lean'])
    out = {}
    for entry in manifest.split(bytes(1)):
        if entry.endswith(b'.lean'):
            metadata, name = entry.split(b'\t')
            out[name.decode()] = metadata.split()[2].decode()
    return out

def digest(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()

def cat(GIT, files):
    with tempfile.TemporaryFile() as batch:
        batch.writelines(key.encode()+b'\n' for key in files.values())
        batch.seek(0)
        with sp.Popen(GIT+['cat-file','--batch'],stdin=batch,stdout=sp.PIPE) as p:
            for name,key in files.items():
                sha,typ,n = p.stdout.readline().split()
                data = p.stdout.read(int(n))
                if sha.decode()!=key or typ!=b'blob' or p.stdout.read(1)!=b'\n' or digest(data)!=key:
                    raise ValueError(name)
                yield name,data
            if p.wait():
                raise RuntimeError('git cat-file')

def candidates(name, data, refs, lookup, changed):
    by_file = defaultdict(list)
    for v in values(data):
        for obj in lookup.get(v,()):
            by_file[obj].append(v)
    for obj, common in sorted(by_file.items()):
        if len(common) >= 3:
            yield dict(external=name,changed=changed,local=refs[obj],
                       values=[str(v) for v in sorted(common)])

def main(repo):
    git = ['git','--no-replace-objects','--git-dir',str(repo)]
    old,now = tree(git,OLD),tree(git,NEW)
    local_blobs,refs,lookup = local()
    changed = {n for n in now if old.get(n)!=now[n]}
    hits,exact,nbytes = [],[],0
    for name,data in cat(git,now):
        nbytes += len(data)
        if data == local_blobs.get(now[name]):
            exact.append([name,refs[now[name]]])
        hits.extend(candidates(name,data,refs,lookup,name in changed))
    if not any(t['external'].endswith('/Three89/Heights.lean') and
               any(p.endswith('/MathComparison.lean') for p in t['local']) for t in hits):
        raise ValueError('Known shared interval set was not recovered')
    return dict(base=OLD,head=NEW,local_paths=sum(map(len,refs.values())),
                distinct_local=len(refs),local_values=len(lookup),before=len(old),
                paths=len(now),size=nbytes,added_or_modified=len(changed),
                nonascii=[k for k in now if not k.isascii()],equal_files=exact,
                matched_pairs=len(hits),changed_pairs=sum(t['changed'] for t in hits),
                candidates=hits)

if __name__ == '__main__':
    print(json.dumps(main(Path(sys.argv[1]).resolve()),ensure_ascii=False,indent=2))
