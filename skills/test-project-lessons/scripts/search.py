#!/usr/bin/env python3
"""Propose an unmeasured neighbor from a bounded parameter grid. No candidate is run here."""
import argparse, json, math, hashlib
from pathlib import Path
from dataclasses import dataclass

def canonical(obj):
    return json.dumps(obj,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False)
def identity(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

@dataclass(frozen=True)
class ParameterBounds:
    minimum:float
    maximum:float
    def require(self,v):
        if type(v) not in (int,float) or not math.isfinite(v) or not self.minimum<=v<=self.maximum:
            raise ValueError('Parameter outside finite bounds')
        return v
    def clamp(self,v):
        return max(self.minimum,min(self.maximum,v))

class NodeGrid:
    def __init__(self,spec):
        self.spec=spec
        self.tag=identity(spec)
        self.axes=spec['axes']
        if not self.axes or not spec['objective'] or not spec['conditions']:raise ValueError('Missing experiment description')
        self.options={}
        for k,node in sorted(self.axes.items()):
            choices=node['values']
            if not choices or len({canonical(v)for v in choices})!=len(choices):raise ValueError('Empty or duplicate choices')
            kind=node['kind']
            if kind in ('integer_range','number'):
                bounds=ParameterBounds(*node['bounds'])
                if bounds.minimum>bounds.maximum:raise ValueError('Reversed range')
                for x in choices:
                    bounds.require(x)
                    if kind=='integer_range' and type(x)!=int:raise ValueError('Require integer choices')
                if sorted(choices)!=choices:raise ValueError('Sort numeric choices')
            elif kind=='boolean':
                if any(type(x)!=bool for x in choices):raise ValueError('Use booleans')
            elif kind=='choice':
                if any(type(x)!=str for x in choices):raise ValueError('Use string choices')
            else:raise ValueError('Invalid parameter type')
            self.options[k]=choices
        self.start=spec['start']
        if not self.valid(self.start):raise ValueError('Invalid starting parameters')
        for bad in self.spec.get('exclude',[]):
            if not bad or any(k not in self.options or canonical(v) not in map(canonical,self.options[k]) for k,v in bad.items()):
                raise ValueError('Unknown constraint')
    def valid(self,row):
        return (set(row)==set(self.axes) and all(canonical(v) in map(canonical,self.options[k]) for k,v in row.items()) and
                not any(all(row.get(k)==v for k,v in bad.items()) for bad in self.spec.get('exclude',[])))
    def neighbors(self,row):
        if not self.valid(row):raise ValueError('Unknown cell')
        for k,items in self.options.items():
            pos=items.index(row[k])
            if self.axes[k]['kind'] in ('integer_range','number'):
                indices=sorted({ParameterBounds(0,len(items)-1).clamp(pos+delta)for delta in (-1,1)})
            else:indices=range(len(items))
            for ix in indices:
                if ix==pos:continue
                change={**row,k:items[ix]}
                if self.valid(change):yield change

class GridLedger:
    phases='represented applicable proposed dispatched evaluated verified promoted'.split()
    def __init__(self,grid):
        self.grid=grid
        self.records={}
    def ingest(self,e):
        cell=e['cell']
        tag=identity(cell)
        if e['grid']!=self.grid.tag or not self.grid.valid(cell):raise ValueError('Inconsistent parameter grid')
        previous=self.records.get(tag)
        if e['phase'] not in self.phases:raise ValueError('Unknown phase')
        rank=self.phases.index(e['phase'])
        if rank!=(self.phases.index(previous['phase'])+1 if previous else 0):raise ValueError('Record every transition in order')
        record={**(previous or {}),'cell':cell,'phase':e['phase']}
        if e['phase']=='evaluated':
            score=e['cost']
            if type(score) not in (float,int) or not math.isfinite(score) or score<0 or not e['evidence']:
                raise ValueError('Record measured cost and evidence reference')
            record.update(cost=score,evidence=e['evidence'])
        if e['phase']=='verified':
            if type(e['passed'])!=bool or not e['check']:raise ValueError('Record validation result')
            record.update(passed=e['passed'],check=e['check'])
        if e['phase']=='promoted' and not previous['passed']:raise ValueError('Failed validation')
        self.records[tag]=record
    def next(self):
        options=[v for v in self.records.values()if v['phase']=='promoted']
        best=min(options,key=lambda x:(x['cost'],identity(x['cell'])))['cell'] if options else None
        candidates=self.grid.neighbors(best) if best is not None else [self.grid.start]
        for c in candidates:
            row=self.records.get(identity(c))
            if row is None or row['phase'] in self.phases[:self.phases.index('proposed')]:
                start=0 if row is None else self.phases.index(row['phase'])+1
                return [dict(grid=self.grid.tag,cell=c,phase=k)for k in self.phases[start:self.phases.index('dispatched')]]
        return []

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('grid',type=Path)
    p.add_argument('--ledger',type=Path)
    args=p.parse_args()
    ledger=GridLedger(NodeGrid(json.loads(args.grid.read_text(encoding='utf-8'))))
    if args.ledger:
        with args.ledger.open(encoding='utf-8') as f:
            for line in f:
                if line.strip():ledger.ingest(json.loads(line))
    for item in ledger.next():print(canonical(item))
