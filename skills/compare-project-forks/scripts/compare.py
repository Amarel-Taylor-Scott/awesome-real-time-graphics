#!/usr/bin/env python3
"""Compare two existing Git commits. No repository code, network fetch or checkout."""
import argparse,json,os,re,subprocess
from pathlib import Path
def compare(repo,up,tip,timeout):
    if not all(re.fullmatch(r'(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})',s)for s in (up,tip)):raise ValueError('Provide full commit IDs')
    env={k:os.environ[k]for k in ('PATH','SYSTEMROOT','LANG') if k in os.environ}
    env.update(GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT='0',GIT_NO_LAZY_FETCH='1',GIT_ALLOW_PROTOCOL='',GIT_NO_REPLACE_OBJECTS='1',GIT_OPTIONAL_LOCKS='0')
    def git(*parts,allow_one=False):
        cmd=['git','-c','core.hooksPath='+os.devnull,'-c','core.fsmonitor=false','-c','protocol.allow=never','-c','maintenance.auto=false',*parts]
        p=subprocess.run(cmd,cwd=repo,env=env,capture_output=True,timeout=timeout)
        if allow_one and p.returncode==1:return ''
        if p.returncode:raise ValueError('Cannot read local '+parts[0]+'. Check commit availability and repository permissions.')
        return p.stdout.decode('utf-8','replace')
    up,tip=[git('rev-parse','--verify',v+'^{commit}').strip()for v in (up,tip)]
    shallow=git('rev-parse','--is-shallow-repository').strip()=='true'
    bases=git('merge-base','--all',up,tip,allow_one=True).split()
    def delta(a,b):
        raw=git('diff','--no-ext-diff','--no-textconv','--name-status','--no-renames','-z',a,b,'--')
        items=raw.split('\x00')[:-1]
        if len(items)%2:raise ValueError('Unexpected name list')
        return [{'change':op,'path':name}for op,name in zip(items[::2],items[1::2])]
    result={'upstream':up,'fork':tip,'shallow':shallow,'merge_bases':bases,'tip_difference':delta(up,tip)}
    if not bases or shallow:
        result['history']='shallow history'if shallow else 'no common ancestor'
        return result
    behind,ahead=map(int,git('rev-list','--left-right','--count',up+'...'+tip).split())
    result.update(history='connected',ahead=ahead,behind=behind,from_base={a:delta(a,tip)for a in bases})
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mirror',type=Path);p.add_argument('upstream');p.add_argument('fork')
    p.add_argument('--out',type=Path);p.add_argument('--timeout',type=float,default=45)
    a=p.parse_args();out=json.dumps(compare(a.mirror,a.upstream,a.fork,a.timeout),indent=2,ensure_ascii=False)
    if a.out:
        with a.out.open('x',encoding='utf-8')as f:f.write(out+'\n')
    else:print(out)
