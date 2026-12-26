#!/usr/bin/env python3
"""Hash one regular file and extract bounded dependency hints without running anything."""
import argparse,collections,datetime as dt,hashlib,json,re,os,stat
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser

class References(HTMLParser):
    def __init__(self):
        super().__init__();self.count=collections.Counter()
    def note(self,value):
        value=(value or '').strip().lower()
        if not value or value.startswith('#'):return
        if value.startswith(('data:','blob:')):self.count['embedded']+=1
        elif value.startswith(('//','http:','https:')):self.count['remote']+=1
        elif ':'in value.split('/')[0]:self.count['other_scheme']+=1
        else:self.count['relative_or_bare']+=1
    def handle_starttag(self,tag,attrs):
        for name,value in attrs:
            if name in ('src','poster','srcset') or name=='href' and tag in ('link','use','image') or name=='data' and tag=='object':
                self.note(value)

def inspect(file,source,cap,commit):
    p=urlsplit(source)
    if p.scheme!='https' or not p.hostname or p.password or p.username or p.query or p.fragment or any(c.isspace() for c in source):
        raise ValueError('Supply an unsigned canonical page with HTTPS and no query or fragment')
    if file.is_symlink() or not file.is_file():raise ValueError('Choose a regular file')
    if cap<0:raise ValueError('The scan size must be nonnegative')
    if commit and not re.fullmatch(r'(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})',commit):raise ValueError('Expected a full commit ID')
    want=file.suffix.lower() in ('.html','.htm')
    with file.open('rb')as f:
        first=os.fstat(f.fileno())
        if not stat.S_ISREG(first.st_mode):raise ValueError('File type changed')
        digest=hashlib.file_digest(f,'sha256').hexdigest()
        f.seek(0);data=f.read(cap) if want else b''
        last=os.fstat(f.fileno())
    if (first.st_size,first.st_mtime_ns)!=(last.st_size,last.st_mtime_ns):raise ValueError('File changed during scan')
    out={'observed_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'source':source,'revision':commit,'bytes':last.st_size,'sha256':digest,'executed':False,'offline_status':'untested'}
    if want:
        parser=References();s=data.decode('utf-8',errors='replace')
        parser.feed(s)
        for match in re.finditer(r"""(?:\b(?:fetch|Worker|import|url)\s*\(\s*|\b(?:import|from)\s*)['"]([^"'\n]{1,2048})['"]""",s):
            parser.note(match.group(1))
        out['static_hints']={'bytes_scanned':len(data),'truncated':len(data)<last.st_size,'counts':dict(parser.count)}
    return out

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('file',type=Path);a.add_argument('--source',required=True)
    a.add_argument('--revision');a.add_argument('--scan-mib',type=int,default=8);a.add_argument('--out',type=Path)
    opt=a.parse_args();row=inspect(opt.file,opt.source,opt.scan_mib*1024**2,opt.revision)
    body=json.dumps(row,indent=2,ensure_ascii=False)
    if opt.out:
        with opt.out.open('x',encoding='utf-8')as f:f.write(body+'\n')
    else:print(body)
