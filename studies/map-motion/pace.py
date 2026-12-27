from bisect import bisect_left
from math import dist
from statistics import fmean, pstdev
import csv
import sys

BENDS = [(60., 280.), (70., 250.), (500., 40.), (610., 180.)]
LINE = [(0., 0.), (120., 0.), (240., 0.), (360., 0.)]
COUNT = 240


def at(points, t):
    u = 1 - t
    basis = (u**3, 3*u*u*t, 3*u*t*t, t**3)
    return tuple(sum(w*x for w,x in zip(basis, axis)) for axis in zip(*points))


def sample(points, divisions, count=COUNT):
    if divisions:
        dense = [at(points, i/divisions) for i in range(divisions+1)]
        lengths = [0.]
        for a,b in zip(dense, dense[1:]):
            lengths.append(lengths[-1] + dist(a,b))
    result = [at(points, 0.)]
    for i in range(1, count-1):
        t = i/(count-1)
        if divisions:
            wanted = t*lengths[-1]
            j = bisect_left(lengths, wanted, 1)
            s = lengths[j] - lengths[j-1]
            part = (wanted-lengths[j-1])/s if s else 0.
            t = (j - 1 + part)/divisions
        result.append(at(points, t))
    result.append(at(points, 1.))
    assert len(result)==count and result[0]==points[0] and result[-1]==points[-1]
    return result


def stats(path):
    lengths = [dist(a,b) for a,b in zip(path,path[1:])]
    return (fmean(lengths), min(lengths), max(lengths),
            pstdev(lengths)/fmean(lengths), max(lengths)/min(lengths))


if __name__=='__main__':
    tab = csv.writer(sys.stdout,lineterminator='\n')
    tab.writerow(['path','lookup_divisions','positions','mean_step','min_step','max_step',
                  'cv','max_over_min'])
    for title,points in [('bend',BENDS),('straight',LINE)]:
        values = {}
        for n in [0,32,200,1024,4096]:
            row = stats(sample(points,n))
            tab.writerow([title,n,COUNT]+['%.9f'%x for x in row])
            values[n]=row[3]
        if title=='bend': assert values[4096] < values[0]
        else: assert max(values.values()) < 1e-10
