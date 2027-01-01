"""Synthetic incidence controls built solely from the public multiplicity table."""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import json

source = Path(__file__).resolve().parents[2] / 'evidence/december-12/shared-views-0635.json'
totals = json.loads(source.read_text())['view_incidence_totals']
counts = {int(k):v for k,v in totals['points_by_appearance_count'].items()}
n = totals['planes']
if n != 72 or counts != {1:1728,2:432,3:576,12:24}:
    raise ValueError('Different source data')

def build(cyclic):
    out=[]
    for d,number in sorted(counts.items()):
        stride = 1 if cyclic and d in (2,3) else d
        repeats,rem = divmod(number,n//stride)
        if rem or n%stride:
            raise ValueError('Nonintegral multiplicities')
        for s in range(0,n,stride):
            sites = frozenset((s+i)%n for i in range(d))
            out.extend([sites]*repeats)
    if Counter(map(len,out)) != counts or len(out) != totals['unique_points']:
        raise ValueError('Wrong point histogram')
    if Counter(i for v in out for i in v) != Counter({i:64 for i in range(n)}):
        raise ValueError('Wrong incidence degrees')
    if sum(map(len,out)) != totals['appearances']:
        raise ValueError('Wrong total')
    return out

def crossing(assignment, side):
    return sum(bool(v & side) and bool(v - side) for v in assignment)

def main():
    half=set(range(n//2))
    even=set(range(0,n,2))
    avg=sum(m*(1-Fraction(2*comb(n//2,d),comb(n,d))) for d,m in counts.items())
    value={'mean_log2_rank':str(avg),'decimal':float(avg)}
    for use_cycle,name in [(False,'blocks'),(True,'cycle')]:
        assignment=build(use_cycle)
        value[name]={'first_half':crossing(assignment,half),'even_sites':crossing(assignment,even)}
    return value

if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
