#!/usr/bin/env python3
"""List possible reading locations in a trusted, read-only snapshot. Never runs project code."""
import argparse, collections, hashlib, json, os, re, stat
from pathlib import Path

RULES = Path(__file__).resolve().parents[1] / 'references/signals.json'

def trace(root, config):
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Provide a real directory')
    root = root.resolve()
    if root in (Path(root.anchor), Path.home()):
        raise ValueError('Select a specific project')
    tokens = {t.casefold(): (category,t) for category,terms in config['themes'].items() for t in terms}
    if any(not w for w in tokens) or not tokens:
        raise ValueError('Supply nonempty, literal search terms')
    rx = re.compile('|'.join(map(re.escape,sorted(tokens,key=len,reverse=True))),re.I|re.ASCII)
    def positive(k):
        n = config[k]
        if type(n)!=int or n<=0:raise ValueError(k+' must be a positive integer')
        return n
    cap = positive('file_mib')*1024**2
    budget = positive('total_mib')*1024**2
    total = positive('maximum_files')
    per_term = positive('hits_per_term')
    max_depth = positive('maximum_depth')
    max_entries = positive('maximum_entries')
    reasons = collections.Counter()
    entries = files = used = 0
    found = []
    todo = [(root,0)]
    stop = None
    root_device = root.stat().st_dev
    extensions = set(config['extensions'])
    ignore = set(config['ignore'])
    while todo and not stop:
        directory,depth = todo.pop()
        batch = []
        try:
            with os.scandir(directory) as it:
                for e in it:
                    if entries>=max_entries:
                        stop='entry limit'
                        break
                    entries+=1
                    batch.append(e)
        except OSError:
            reasons['directory read error']+=1
            continue
        for e in sorted(batch,key=lambda f:f.name):
            path = Path(e.path)
            if e.name in ignore or e.name.startswith('.') or e.is_symlink():
                reasons['excluded']+=1
                continue
            try:
                st = e.stat(follow_symlinks=False)
                if st.st_dev != root_device:
                    reasons['device']+=1
                    continue
                if stat.S_ISDIR(st.st_mode):
                    if depth>=max_depth:reasons['depth']+=1
                    else:todo.append((path,depth+1))
                    continue
                if not stat.S_ISREG(st.st_mode) or path.suffix.casefold() not in extensions:
                    reasons['type']+=1
                    continue
                if st.st_size>cap:
                    reasons['large']+=1
                    continue
                if files>=total or st.st_size+used>budget:
                    stop='file or byte limit'
                    break
                with path.open('rb') as handle:
                    data = handle.read(st.st_size+1)
                if len(data)!=st.st_size:raise ValueError('Snapshot changed during scan')
            except OSError:
                reasons['file read error']+=1
                continue
            files+=1
            used+=len(data)
            if b'\0' in data:
                reasons['binary']+=1
                continue
            hits = collections.defaultdict(lambda: collections.defaultdict(list))
            for number,line in enumerate(data.decode('utf-8','replace').splitlines(),1):
                for occurrence in rx.finditer(line):
                    topic,token = tokens[occurrence.group(0).casefold()]
                    where = hits[topic][token]
                    if len(where)<per_term and (not where or number!=where[-1]):where.append(number)
            if hits:
                found.append({'path':path.relative_to(root).as_posix(),'sha256':hashlib.sha256(data).hexdigest(),'lines':hits})
    return dict(scope='static hints only',files_read=files,entries=entries,bytes_read=used,stopped_at=stop,skipped=reasons,hits=found)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('snapshot',type=Path)
    cli.add_argument('--config',type=Path,default=RULES)
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    result=trace(args.snapshot,json.loads(args.config.read_text(encoding='utf-8')))
    report=json.dumps(result,indent=2,ensure_ascii=True)
    if args.out:
        with args.out.open('x',encoding='utf-8') as file:file.write(report+'\n')
    else:print(report)
