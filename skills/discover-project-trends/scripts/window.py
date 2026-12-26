#!/usr/bin/env python3
"""Compute UTC coverage boundaries. Never schedules or performs searches."""
import argparse,datetime as dt,json,math
def utc(value):
    t=dt.datetime.fromisoformat(value.replace('Z','+00:00'))
    if t.tzinfo is None:raise argparse.ArgumentTypeError('Include a timezone or Z')
    return t.astimezone(dt.timezone.utc)
def iso(t):return t.isoformat().replace('+00:00','Z')
def window(end,prior,days,overlap,interval):
    if days<=0 or not all(math.isfinite(n)for n in (overlap,interval))or overlap<0 or interval<=0:raise ValueError('Check duration, overlap and interval')
    if prior and prior>end:raise ValueError('Checkpoint is in the future')
    gap=dt.timedelta(hours=overlap)
    first=prior-gap if prior else dt.datetime.combine(end.date()-dt.timedelta(days=days-1),dt.time.min,tzinfo=dt.timezone.utc)
    return {'from_inclusive':iso(first),'through_inclusive':iso(end),'date_search':{'start':str(first.date()),'end':str(end.date())},
        'next_if_successful':{'from_inclusive':iso(end-gap),'through_inclusive':iso(end+dt.timedelta(hours=interval))}}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--end',type=utc,required=True);p.add_argument('--previous-success',type=utc)
    p.add_argument('--calendar-days',type=int,default=30);p.add_argument('--overlap-hours',type=float,default=48);p.add_argument('--interval-hours',type=float,default=6)
    a=p.parse_args()
    print(json.dumps(window(a.end,a.previous_success,a.calendar_days,a.overlap_hours,a.interval_hours),indent=2))
