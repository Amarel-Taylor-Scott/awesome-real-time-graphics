#!/usr/bin/env python3
"""Check two matched, opaque 8-bit RGB PNGs and optional timing records."""
import argparse, hashlib, json, math, statistics
from pathlib import Path
import numpy as np
from PIL import Image

def image_id(path):
    with path.open('rb') as f:
        head=f.read(26)
        if head[:8]!=b'\x89PNG\r\n\x1a\n' or head[12:16]!=b'IHDR' or head[24:26]!=b'\x08\x02':
            raise ValueError('Use ordinary truecolor RGB PNG files without alpha at 8 bits per channel')
        f.seek(0)
        return hashlib.file_digest(f,'sha256').hexdigest()

def compare(ref,trial,tolerance,rows):
    if not 0<=tolerance<=255 or rows<1:raise ValueError('Check tolerance and block size')
    out={'reference':image_id(ref),'candidate':image_id(trial),'units':'8-bit RGB code values, no transfer conversion'}
    counts=np.zeros(256,dtype=np.int64)
    over=pixels=changed=0
    lo,hi=[255]*3,[0]*3
    with Image.open(ref) as a, Image.open(trial) as b:
        if a.size!=b.size or a.mode!='RGB' or b.mode!='RGB' or getattr(a,'n_frames',1)!=1 or getattr(b,'n_frames',1)!=1:
            raise ValueError('Match the image size and format. Use still RGB frames.')
        w,h=a.size
        out.update(width=w,height=h)
        for y in range(0,h,rows):
            region=(0,y,w,min(h,y+rows))
            r=np.asarray(a.crop(region),dtype=np.int16)
            t=np.asarray(b.crop(region),dtype=np.int16)
            diff=np.abs(t-r)
            counts+=np.bincount(diff.ravel(),minlength=len(counts))
            maximum=diff.max(axis=2)
            lo=np.minimum(lo,t.min(axis=(0,1)));hi=np.maximum(hi,t.max(axis=(0,1)))
            pixels+=maximum.size
            changed+=int(np.count_nonzero(maximum))
            over+=int(np.count_nonzero(maximum>tolerance))
    out.update(pixels=pixels,mean_abs=float(np.dot(np.arange(256),counts)/(pixels*3)),
               p99=int(np.searchsorted(counts.cumsum(),pixels*3*.99)),maximum=int(np.flatnonzero(counts)[-1]),
               changed_pixels=changed,tolerance=tolerance,pixels_above_tolerance=over,
               constant_candidate=bool(np.all(lo==hi)))
    return out

def timing_summary(path):
    runs=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(runs,list) or not runs:raise ValueError('Provide one record per independent launch')
    ms=[];peaks=[]
    for record in runs:
        times=record['frame_ms']
        peak=record['peak_pss_mib']
        if not isinstance(times,list) or not times or any(type(x) not in (int,float) or not math.isfinite(x) or x<=0 for x in [peak,*times]):
            raise ValueError('Require positive, finite values')
        peaks.append(peak)
        ms.append(times)
    med=[statistics.median(a)for a in ms]
    frames=[t for run in ms for t in run]
    return dict(launches=len(med),measured_frames=len(frames),median_of_medians_ms=statistics.median(med),
                launch_medians_ms=med,pooled_p95_ms=float(np.percentile(frames,95)),peak_pss_mib=max(peaks))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference',type=Path)
    p.add_argument('trial',type=Path)
    p.add_argument('--tolerance',type=int,required=True)
    p.add_argument('--rows',type=int,default=128)
    p.add_argument('--timing',type=Path)
    p.add_argument('--out',type=Path)
    args=p.parse_args()
    result=compare(args.reference,args.trial,args.tolerance,args.rows)
    if args.timing:result['timing']=timing_summary(args.timing)
    body=json.dumps(result,indent=2,allow_nan=False)
    if args.out:
        with args.out.open('x',encoding='utf-8') as f:f.write(body+'\n')
    else:print(body)
