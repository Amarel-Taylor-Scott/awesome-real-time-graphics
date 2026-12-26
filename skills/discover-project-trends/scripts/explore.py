#!/usr/bin/env python3
"""Generate clickable searches for a date window. Does not access any website."""
from pathlib import Path
from datetime import date, timedelta, datetime, timezone
import urllib.parse as U
import argparse, json, csv, sys, re
CFG=Path(__file__).resolve().parents[1]/'references'/'queries.json'
def clean(term):
    return ' '.join(term.replace('"',' ').split())
def quote(term):return '"'+clean(term)+'"'
def build(topic,profile,start,end,extra,symbols,sites):
    if start>end:raise ValueError('End date precedes start date')
    day=timedelta(days=1)
    topic=clean(topic)
    if not topic:raise ValueError('Enter a topic')
    until=end+day
    stamp=lambda dt:int(datetime.combine(dt,datetime.min.time(),timezone.utc).timestamp())
    first=stamp(start);last=stamp(until)
    span=f'{start}..{end}'
    dated=f'after:{start-day} before:{until}'
    seen=set()
    def emit(kind,q,base,params):
        url=base+'?'+U.urlencode(params)
        if url not in seen:
            seen.add(url)
            yield dict(topic=topic,start_utc=str(start),end_utc=str(end),purpose=kind,query=q,url=url)
    def gh(kind,q,sort='stars'):
        yield from emit(kind,q,'https://github.com/search',dict(q=q,type='repositories',s=sort,o='desc'))
    def web(kind,q):
        yield from emit(kind,q,'https://www.google.com/search',{'q':q})
    anchors=list(dict.fromkeys([topic]+profile['anchors']+extra))
    for word in anchors:
        seed=quote(word)
        yield from gh('Created in window', f'{seed} in:name,description,readme created:{span}')
        yield from gh('Older project updated', f'{seed} in:name,description,readme created:<{start} pushed:{span}', 'updated')
        yield from gh('Fork lead', f'{seed} in:name,description,readme fork:only pushed:{span}', 'updated')
        yield from web('Primary announcement',f'{seed} {dated}')
        sq=f'{seed} since:{start} until:{until} -filter:replies'
        yield from emit('X posts',sq,'https://x.com/search',dict(q=sq,src='typed_query',f='top'))
        yield from emit('Bluesky posts',sq.replace(' -filter:replies',''),'https://bsky.app/search',dict(q=sq.replace(' -filter:replies','')))
        hn={'query':word,'tags':'story','numericFilters':f'created_at_i>={first},created_at_i<{last}'}
        yield from emit('Hacker News stories',word,'https://hn.algolia.com/api/v1/search',hn)
    for term in profile['terms']+extra:
        if clean(term).casefold()==topic.casefold():continue
        q=quote(topic)+' '+quote(term)
        yield from gh('Related mechanism', f'{q} in:readme created:{span}')
        yield from web('Author evidence',f'{q} {dated}')
    for site in dict.fromkeys(profile['sites']+sites):
        if not re.fullmatch('[A-Za-z0-9./_-]+',site):raise ValueError('Invalid site')
        yield from web('Community',f'site:{site} {quote(topic)} {dated}')
    for word in profile['symbols']+symbols:
        q=quote(word)
        yield from emit('Implementation search without date filter',q,'https://github.com/search',dict(type='code',q=q))
        yield from web('Author explanation',f'{q} {dated}')
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('topic');ap.add_argument('--start',required=True,type=date.fromisoformat);ap.add_argument('--end',required=True,type=date.fromisoformat)
    ap.add_argument('--profile',default='discovery');ap.add_argument('--config',type=Path,default=CFG)
    for flag in ['alias','symbol','site']:ap.add_argument('--'+flag,action='append',default=[])
    ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    profiles=json.loads(args.config.read_text())['profiles']
    if args.profile not in profiles:ap.error('Available profiles '+', '.join(profiles))
    rows=list(build(args.topic,profiles[args.profile],args.start,args.end,args.alias,args.symbol,args.site))
    f=args.out.open('x',encoding='utf-8',newline='') if args.out else sys.stdout
    try:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader()
        for row in rows:
            w.writerow({k:("'"+v if v.lstrip().startswith(('=','+','-','@')) else v) for k,v in row.items()})
    finally:
        if args.out:f.close()
if __name__=='__main__':main()
