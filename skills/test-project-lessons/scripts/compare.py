#!/usr/bin/env python3
"""Judge one measured change. Every score is a cost, so lower is better."""
import argparse, json, math, statistics
from pathlib import Path

def finite(x):
    if type(x) not in (float,int) or not math.isfinite(x) or x<0:
        raise ValueError('Expected a finite, nonnegative number')
    return x

def judge(a,b,gain_pct,drift,limits):
    if not limits:raise ValueError('Set at least one budget')
    if not a.get('objective') or not a.get('conditions') or any(a[k]!=b[k] for k in ('objective','conditions')):
        raise ValueError('Use one objective and matched test conditions')
    if not a['id'] or not b['id'] or a['id']==b['id']:raise ValueError('Give the trials distinct IDs')
    if not 0<=finite(gain_pct)<=100:raise ValueError('Check percentage')
    finite(drift)
    for run in (a,b):
        for key in ('fit','validation','measures'):
            if not isinstance(run[key],dict) or not run[key]:raise ValueError('Missing '+key)
            for v in run[key].values():finite(v)
            if a[key].keys()!=b[key].keys():raise ValueError('Unpaired '+key)
        if run['fit'].keys() & run['validation'].keys():raise ValueError('Reserve different validation observations')
        if type(run['works'])!=bool:raise ValueError('Record works as a boolean')
    if not a['works']:raise ValueError('Fix the baseline before measuring an improvement')
    if not set(limits)<=set(a['measures']):raise ValueError('Budget lacks a measurement')
    pairs={}
    reasons=[]
    if not b['works']:reasons.append('functional check failed')
    for k in ('fit','validation'):
        before,after=[statistics.fmean(r[k].values())for r in (a,b)]
        diffs={key:b[k][key]-a[k][key]for key in a[k]}
        gain=(before-after)/before*100 if before else None
        pairs[k]={'baseline_mean':before,'candidate_mean':after,'improvement_pct':gain,'delta_by_view':diffs}
        if k=='fit' and (gain is None or gain<=0 or gain<gain_pct):reasons.append('insufficient improvement')
        if k=='validation' and max(diffs.values())>drift:reasons.append('validation regressed beyond tolerance')
    for key,cap in limits.items():
        if b['measures'][key]>finite(cap):reasons.append('over budget '+key)
    return {'baseline':a['id'],'candidate':b['id'],'objective':a['objective'],'conditions':a['conditions'],
            'passed_screen':not reasons,'reasons':reasons,'paired_observations':pairs,
            'candidate_measures':b['measures'],'budgets':limits,'min_gain_pct':gain_pct,'allowed_validation_increase':drift}

def read(path):
    def unique(pairs):
        result=dict(pairs)
        if len(result)!=len(pairs):raise ValueError('Duplicate key in input')
        return result
    return json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=unique)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline',type=Path)
    p.add_argument('candidate',type=Path)
    p.add_argument('--limits',type=Path,required=True,help='JSON object of maximum permitted measurements')
    p.add_argument('--min-gain-pct',type=float,required=True)
    p.add_argument('--allow-validation-increase',type=float,required=True,help='Absolute units of the chosen cost')
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    result=judge(read(a.baseline),read(a.candidate),a.min_gain_pct,a.allow_validation_increase,read(a.limits))
    body=json.dumps(result,indent=2,allow_nan=False)
    if a.out:
        with a.out.open('x',encoding='utf-8') as f:f.write(body+'\n')
    else:print(body)
    if not result['passed_screen']:raise SystemExit(2)
