"""Read pinned sources into an empty staging directory. Never execute upstream scripts."""
import subprocess
from pathlib import Path
from corpus import NEW, OLD, archive
import sys, hashlib, json
GIT=['git','--no-replace-objects','--git-dir',str(Path(sys.argv[1]).resolve())]
work=Path(sys.argv[2])
z=archive()

name = 'lean/OAI/NumberTheory/BirchSwinnertonDyer/BSD/P6/Three89/Heights.lean'
def compact(x):
    return ''.join(x.split())
here=Path(__file__).resolve().parent
ours=(here/'Comparison.lean').read_text().split('def regulatorOAI ',1)[1].split(':=',1)[1].splitlines()[0]
for rev in [OLD,NEW]:
    file=subprocess.check_output(GIT+['show',rev+':'+name]).decode()
    expr=file.split('public lemma regulatorE :',1)[1].split(':= by',1)[0].split('E.regulator =',1)[1]
    for raw, short in [('P P','a'),('Q Q','c'),('(P-Q) (P-Q)','w')]:
        expr=expr.replace('E.pairing '+raw,short)
    if compact(expr)!=compact(ours):
        raise ValueError(expr)
    print('PASS RHS',rev,compact(ours))
    original=file.split('private lemma determinant ',1)[1].split('private lemma gram',1)[0].rstrip()
    if rev==OLD:
        first=original
    elif original!=first:
        raise ValueError('Changed determinant lemma')
    bounds=file.split('private lemma heights :',1)[1].split(':= by',1)[0]
    for raw, short in [('P P','a'),('Q Q','c'),('(P-Q) (P-Q)','w')]:
        bounds=bounds.replace('E.pairing '+raw,short)
    if compact(bounds)!=compact('0.324<a ∧ a<0.36 ∧ 0.468<c ∧ c<0.52 ∧ 0.677<w ∧ w<0.74'):
        raise ValueError(bounds)
with (work/'Determinant.lean').open('x') as out:
    out.write('import Mathlib.Tactic\nnamespace Extracted\nlemma determinant '+first+'\nend Extracted\n')

# Check one representative for each of the five newly matched shapes.
results=here.parent/'december-31/results'
def subset(name):
    data=json.loads((results/(name+'.json')).read_text())
    return {entry['digest']:entry for entry in data if entry['type']=='full'}
old, recent=subset('baseline'),subset('declarations')
if len(recent)!=16 or len(recent.keys()-old.keys())!=5:
    raise ValueError('Check the archived shapes')
def external(name):
    return subprocess.check_output(GIT+['show',NEW+':'+name]).decode()
parts={}
for key in sorted(recent.keys()-old.keys()):
    for side in ('local','external'):
        (name,i,j,sym,*tail)=recent[key][side][0]
        code=external(name) if side=='external' else z.read(name).decode()
        block='\n'.join(code.splitlines()[i-1:j]).strip()
        if sym not in block:
            raise ValueError(sym)
        print('CHECK',side,sym,name,i,j,hashlib.sha256(code.encode()).hexdigest())
        parts[sym]=(code,block)
def line(sym,prefix):
    [value]=[s for s in parts[sym][0].splitlines() if s.startswith(prefix)]
    return value
polar='lean/OAI/MathematicalPhysics/VacuumCollapse/StableAttractors/Fifth/Canon/Polar.lean'
[ex]=[s for s in external(polar).splitlines() if s.startswith('def ex (t : ℝ)')]
print('CHECK external ex',polar,hashlib.sha256(external(polar).encode()).hexdigest())
projection=['import Mathlib.Tactic','import Mathlib.Analysis.SpecialFunctions.Complex.Circle',
            'import Mathlib.Analysis.Calculus.Deriv.Prod','noncomputable section','namespace Sample',
            line('phase_add','def phase ('),parts['phase_add'][1],ex,parts['ex_add'][1],
            line('line','abbrev Plane'),parts['line'][1],
            line('d_line','variable {E F : Type*}').replace('{E F :','{E :'),parts['d_line'][1],
            line('suma','abbrev Toro'),line('suma','abbrev Par'),line('suma','def fases'),
            parts['suma'][1],line('e_add','local notation "T"'),line('e_add','def e ('),parts['e_add'][1],
            'end Sample','end']
with (work/'Sample.lean').open('x') as out:
    out.write('\n\n'.join(projection)+'\n')

track='lean/OAI/NumberTheory/Langlands/WeightMonodromy/HighDigits/Hankel/Track.lean'
(work/'Track.lean').write_text(external(track))
prefix='papers/relational-change-v0.25-public/source/'
inputs=['lean/Principios/Records','lean/Principios/Representation','lean/Language',
        'lean/Composition','lean/Modelos','dynamics/universal-closure/Universal',
        'dynamics/universal-closure/BinaryExample','response/MathComparison',
        'geometry/OrderTest','geometry/OrderLimit','measures/LinearFluidInvariant']
for path in inputs:
    dest=work/(path.removeprefix('lean/') if path.startswith('lean/') else Path(path).name)
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.with_suffix('.lean').write_bytes(z.read(prefix+path+'.lean'))
(work/'Hankel.lean').write_bytes(z.read('experiments/bsd-pendulum/independent-lean/Hankel.lean'))
z.close()
