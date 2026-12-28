"""Run with Python 3. No packages or data files required.

One gene pair. All four people have the same old difference, +0.5.
Observed new differences are -1.5, -1.5, +0.5 and +0.5.
Forecast a change by averaging the changes in the two trainers.
"""
from collections import Counter
from itertools import combinations
from fractions import Fraction
people = range(4)
old = [0.5]*4
new = [-1.5,-1.5,0.5,0.5]
def forecast(i, j, k):
    change = ((new[j]-old[j]) + (new[k]-old[k]))/2
    return (i, tuple(sorted([j,k])), old[i]+change <= -0.5, new[i] <= -0.5)
def evaluate(reciprocal):
    singles = Counter()
    truth = calls = hits = 0
    for i, j in combinations(people, 2):
        a,b = sorted(set(people)-{i,j})
        for x,y in [(a,b),(b,a)]:
            p = forecast(i,x,j if reciprocal else y)
            q = forecast(j,y,i if reciprocal else x)
            singles.update([p,q])
            truth += p[3] and q[3]
            calls += p[2] and q[2]
            hits += p[2] and q[2] and p[3] and q[3]
    assert len(singles)==12 and set(singles.values())=={2}
    return singles,(truth,calls,hits,Fraction(2*hits,truth+calls))
first,a = evaluate(False)
second,b = evaluate(True)
assert first == second and a[-1]!=b[-1]
print('Schedule, truth, calls, hits, joint F1')
print('Both held out', *a)
print('Reciprocal with distinct outside trainers', *b)
