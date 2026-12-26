#!/usr/bin/env python3
"""Recheck the numbers and local cross-references in this snapshot without network access."""
import csv, hashlib, json, math, re, statistics
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import unquote, urlsplit

BASE = Path(__file__).resolve().parent
DATA = BASE / 'data'

def require(value, why):
    if not value:
        raise ValueError(why)

def load(name):
    return json.loads((DATA / (name + '.json')).read_text(encoding='utf-8'))

def read(name):
    with (DATA / (name + '.csv')).open(encoding='utf-8',newline='') as file:
        return list(csv.DictReader(file))

def sha(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file,'sha256').hexdigest()

def digest(value):
    return re.fullmatch('[a-f0-9]{64}',value)

def percentile(values,q):
    ordered=sorted(values)
    pos=q*(len(ordered)-1)
    i=math.floor(pos)
    return ordered[i]+(ordered[math.ceil(pos)]-ordered[i])*(pos-i)

def check_links():
    count=0
    files=[BASE/'README.md',BASE/'CONTRIBUTING.md']
    for folder in ('skills','systems','engines','research','worlds','studies'):
        files.extend((BASE/folder).rglob('*.md'))
    for p in files:
        for url in re.findall(r'\]\(([^)\n]*)\)',p.read_text(encoding='utf-8')):
            target=urlsplit(url)
            if target.scheme:
                require(target.scheme=='https' and target.hostname and not target.username and not target.password,'Unexpected URL in '+str(p))
                continue
            dest=(p.parent/unquote(target.path)).resolve()
            require(dest.is_relative_to(BASE) and dest.is_file(),'Broken local link '+str(dest))
            count+=1
    return count

def check_catalog():
    worlds=read('interactive')
    require(len(worlds)==len({r['sha256'] for r in worlds}), 'Duplicate HTML digest')
    for r in worlds:
        require(digest(r['sha256']) and r['status']=='A' and int(r['bytes'])>0 and r['interaction'] and
                re.fullmatch('[a-f0-9]{40}',r['project_revision']) and int(r['evidence_frames'])>1,r['title'])
    systems=read('systems')
    require(len(systems)==len({r['source']for r in systems}),'Duplicate system URL')
    for r in systems:
        require(r['exercise'] and r['source'].startswith('https://'),r['project'])
    return len(worlds),Counter(r['kind']for r in systems)

def check_telemetry():
    launches=defaultdict(list)
    for r in load('launches'):
        require(digest(r['first_png_sha256']) and all(t>0 and math.isfinite(t)for t in r['measured_ms']),r['id'])
        launches[r['id']].append(r)
    summary=read('summary')
    require(set(launches)=={x['id']for x in summary} and len(launches)==len(summary),'Launch groups')
    for item in summary:
        group=launches[item['id']]
        samples=[t for r in group for t in r['measured_ms']]
        medians=[statistics.median(r['measured_ms'])for r in group]
        calc={'launches':len(group),'frames':len(samples),'median_ms':statistics.median(medians),
              'low_median_ms':min(medians),'high_median_ms':max(medians),'pooled_p95_ms':percentile(samples,.95),
              'peak_pss_mib':max(r['peak_pss_mib']for r in group)}
        for name,v in calc.items():
            require(math.isclose(float(item[name]),v),item['id']+' '+name)
        require(item['reference']in launches,'Missing reference')
    return sum(map(len,launches.values()))

def check_studies():
    p=load('parity')
    hashes=p['hashes']
    require(hashes['original']==hashes['ordered']==hashes['integrated'],'Triangle order')
    require(all(map(digest,hashes['original'].values())) and hashes['original']['0']==hashes['original'][str(p['sequence_length'])],'Loop closure')
    cases=load('softpipe')
    directory=BASE/'studies'/'images'
    for c,filename in zip(cases,('soft.png','fallback-check.png')):
        require(sha(directory/filename)==c['first_sha256'] and sha(directory/'small-gpu.png')==c['reference_sha256'],'Frame '+filename)
    tiles=read('tile-cache')
    require(len({x['decoded_sha256'] for x in tiles})==1 and digest(tiles[0]['decoded_sha256']),'Decoded sequence changed')
    require(len({int(x['decoded_tiles'])+int(x['cache_hits'])for x in tiles})==1,'Tile requests differ')
    budgets=load('tiles')['settings']['cache_mb']
    for size in budgets:
        row=[r for r in tiles if int(r['decoded_cache_mib'])==size]
        require(len({r['requested_bytes']for r in row})==1,'Mismatched tile reads')
    cycle=load('cycles')
    require(cycle['draw_and_save_s']+cycle['open_s']<=cycle['process_wall_s'] and digest(cycle['sha256']),'Cycles timing')
    seq=load('segments')
    frame=0
    for s in seq['segments']:
        require(frame==s['start'] and digest(s['sha256']) and s['seconds']>0,'Gap or invalid segment')
        frame+=s['frames']
    require(frame==seq['decoded_picture']['decoded_frames'] and not seq['decoded_picture']['adjacent_gray_change']['identical_pairs'],'Picture length or repeated frames')
    for w in load('waterfall'):
        require(digest(w['sha256']) and w['bytes']>0 and not w['extra_requests'] and not w['script_errors'],'Waterfall build')
    return frame, sum(i['seconds']for i in seq['segments'])

if __name__=='__main__':
    count=check_links()
    n,kinds=check_catalog()
    launches=check_telemetry()
    frames,seconds=check_studies()
    print(f'Checked {count} local links, {n} HTML records and {sum(kinds.values())} system records.')
    print(f'Checked {launches} independent launches and a sequence of {frames} frames in {seconds:.2f} process seconds.')
    print('Local evidence checks passed. No network calls or rerenders performed.')
