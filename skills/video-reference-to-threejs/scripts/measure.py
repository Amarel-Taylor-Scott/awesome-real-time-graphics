#!/usr/bin/env python3
"""Track stationary landmarks in one continuous view and test if it supports metric-free 3D."""
import argparse,json,math,subprocess as sp,shutil,hashlib,re
from pathlib import Path
import numpy as np
import cv2 as cv
HERE=Path(__file__).resolve().parent
def geometry(pts,start,end,K,good,t):
    a=pts[start,good];b=pts[end,good]
    M,mask=cv.findEssentialMat(a,b,K,method=cv.RANSAC,prob=t['confidence'],threshold=t['pose_error'])
    if M is None:raise ValueError('No two-view model. Choose a single uncut shot with fixed surfaces.')
    sel=mask.ravel()!=0
    A=a[sel];B=b[sel]
    if len(A)<t['minimum_points']:raise ValueError('Too few geometrically consistent matches.')
    # Test both rotations and both translation signs. Cheirality selects the physical solution.
    R1,R2,v=cv.decomposeEssentialMat(M[:3])
    projection=K@np.eye(3,4)
    best=None
    for R in (R1,R2):
        for T in (v,-v):
            second=K@np.hstack((R,T))
            X=cv.triangulatePoints(projection,second,A.T,B.T).T
            X=X[:,:3]/np.where(abs(X[:,3:])<t['homogeneous_floor'],np.nan,X[:,3:])
            Y=X@R.T+T.ravel()
            front=np.isfinite(X).all(1)&(X[:,2]>0)&(Y[:,2]>0)
            if best is None or front.sum()>best[0]:best=(int(front.sum()),R,T,X,Y,front)
    count,R,T,X,Y,front=best
    def reproj(Z):
        rays=Z@K.T
        return rays[:,:2]/rays[:,2:]
    err=np.maximum(np.linalg.norm(reproj(X)-A,axis=1),np.linalg.norm(reproj(Y)-B,axis=1))
    rays=X+T.ravel()@R
    parallax=np.rad2deg(np.arccos(np.clip(np.sum(X*rays,axis=1)/(np.linalg.norm(X,axis=1)*np.linalg.norm(rays,axis=1)),-1,1)))
    keep=front&(err<t['triangulate_error'])&(parallax>t['min_parallax_deg'])
    return np.where(good)[0][sel][keep],X[keep],err[keep],parallax[keep],R,T,count
def frames(args,t):
    p=args.input.resolve()
    meta=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',str(p)]))
    if not meta['streams']:raise ValueError('No video')
    stream=meta['streams'][0];w=min(stream['width'],t['scan_width']);h=round(w*stream['height']/stream['width']/2)*2
    limit=float(meta['format']['duration'])
    if args.start<0 or args.start+args.seconds>limit+t['seek_margin_s']:raise ValueError('Select a range inside the video')
    if not t['minimum_s']<=args.seconds<=t['max_seconds']:raise ValueError('Select a shorter, single continuous shot')
    cmd=['ffmpeg','-nostdin','-loglevel','error','-ss',str(args.start),'-threads',str(t['ffmpeg_threads']),'-i',str(p),'-an','-sn','-dn','-t',str(args.seconds),'-map','0:v:0','-vf',"setpts=PTS-STARTPTS,fps="+str(t['sample_rate'])+":start_time=0,scale="+str(w)+":"+str(h)+":flags=area",'-pix_fmt','rgb24','-f','rawvideo','pipe:1']
    cv.setNumThreads(t['opencv_threads']);cv.setRNGSeed(t['seed'])
    grays=[];first=None
    with sp.Popen(cmd,stdout=sp.PIPE) as proc:
        while True:
            b=proc.stdout.read(w*h*3)
            if not b:break
            if len(b)!=w*h*3:raise ValueError('Short frame')
            image=np.frombuffer(b,dtype='u1').reshape(h,w,3)
            if not grays:first=image.copy()
            grays.append(cv.cvtColor(image,cv.COLOR_RGB2GRAY))
        if proc.wait():raise ValueError('Decode failed.')
    if len(grays)<3:raise ValueError('Insufficient observations.')
    return grays,first,meta
def track(frames,mask,t):
    p=cv.goodFeaturesToTrack(frames[0],maxCorners=t['features'],qualityLevel=t['quality'],minDistance=t['spacing'],mask=mask)
    if p is None or len(p)<t['minimum_points']:raise ValueError('Too few textured regions in the first view.')
    coords=[p[:,0]];alive=[np.ones(len(p),bool)]
    window=t['window'];lk=dict(winSize=(window,window),maxLevel=t['pyramid'])
    h,w=frames[0].shape
    for prev,curr in zip(frames,frames[1:]):
        q,ok,err=cv.calcOpticalFlowPyrLK(prev,curr,p,None,**lk)
        rev,ok2,_=cv.calcOpticalFlowPyrLK(curr,prev,q,None,**lk)
        valid=(ok[:,0]>0)&(ok2[:,0]>0)&(np.linalg.norm(rev-p,axis=2)[:,0]<t['fb_error'])
        valid&=(q[:,0,0]>0)&(q[:,0,1]>0)&(q[:,0,0]<w)&(q[:,0,1]<h)
        alive.append(alive[-1]&valid)
        coords.append(q[:,0])
        p=q
    return np.array(coords),np.array(alive)
def solve(args,t):
    grays,rgb,meta=frames(args,t)
    h,w=grays[0].shape
    roi=np.full((h,w),255,'u1')
    if args.exclude:
        for poly in json.loads(args.exclude.read_text()):
            a=np.asarray(poly)
            if a.ndim!=2 or a.shape[1]!=2 or len(a)<3 or not np.all((a>=0)&(a<=1)):raise ValueError('Masks require normalized polygons')
            cv.fillPoly(roi,[np.round(a*[w,h]).astype('int32')],0)
    pts,alive=track(grays,roi,t)
    f=.5*w/math.tan(math.radians(args.fov)/2)
    K=np.array([[f,0,w*.5],[0,f,h*.5],[0,0,1]],float)
    data={'input':args.input.name,'source':args.source,'credit':args.credit,'basis':args.basis,
          'metadata':meta,'start_s':args.start,'seconds':args.seconds,'fps':t['sample_rate'],'samples':len(grays),
          'analysis_size':[w,h],'fov_x_degrees_assumed':args.fov,'focal_px':f,'thresholds':t,
          'counts':alive.sum(1).tolist(),'motion':[],'geometry':False,'exclusion_mask':json.loads(args.exclude.read_text()) if args.exclude else []}
    with args.input.open('rb') as file:data['sha256']=hashlib.file_digest(file,'sha256').hexdigest()
    best=None
    for i in range(1,len(pts)):
        mask=alive[i]
        if mask.sum()<t['minimum_points']:break
        a,b=pts[0,mask],pts[i,mask]
        H,m=cv.findHomography(a,b,cv.RANSAC,t['homography_error'],confidence=t['confidence'])
        if H is None:break
        delta=np.median(b-a,0)
        drift=np.linalg.norm(b-a,axis=1)
        row=dict(t=i/t['sample_rate'],dx=float(delta[0]),dy=float(delta[1]),median_flow_px=float(np.median(drift)),homography_inliers=float(m.mean()),H=H.round(8).tolist())
        data['motion'].append(row)
        if i<max(2,len(pts)*t['base_fraction']) or m.mean()>t['maximum_plane_fraction']:continue
        if i!=len(pts)-1 and i%max(1,int(t['sample_rate'])):continue
        try:
            ids,X,errors,angles,R,T,front=geometry(pts,0,i,K,mask,t)
        except (cv.error,ValueError):continue
        if len(ids)<t['minimum_points'] or len(ids)<t['minimum_geometry_fraction']*mask.sum():continue
        score=len(ids)*min(float(np.median(angles)),8)/(1+float(np.median(errors)))
        if best is None or score>best[0]:best=(score,ids,X,errors,angles,R,T,i)
    out=args.out
    out.mkdir(parents=True,exist_ok=False)
    def save(label):
        data['status']=label
        (out/'measurement.json').write_text(json.dumps(data,indent=2,allow_nan=False))
        print(label, len(grays),'frames',int(alive[0].sum()),'initial',int(alive[-1].sum()),'survive',data['motion'][-1]['median_flow_px'] if data['motion'] else 'none')
    if len(data['motion'])!=len(pts)-1:
        save('tracking-lost');return
    if best is None:
        save('image-motion-only');return
    _,ids,X,errors,angles,R,T,last=best
    poses=[];test=[];observed=[];train=ids%t['holdout_stride']!=0
    # Exclude one in five triangulated tracks when estimating interior camera poses.
    for i in range(len(pts)):
        ok=alive[i,ids]&train
        if ok.sum()<t['minimum_points']//2:break
        if i==0:
            rotation=np.eye(3);tr=np.zeros((3,1));keep=np.arange(ok.sum())
        elif i==last:rotation=R;tr=T;keep=np.arange(ok.sum())
        else:
            obj=np.ascontiguousarray(X[ok],dtype='f8');pix=np.ascontiguousarray(pts[i,ids[ok]],dtype='f8')
            success,rvec,tr,keep=cv.solvePnPRansac(obj,pix,K,None,iterationsCount=t['ransac_trials'],reprojectionError=t['triangulate_error'],confidence=t['confidence'],flags=cv.SOLVEPNP_EPNP)
            if not success or keep is None or len(keep)<t['minimum_pose_inliers']*len(obj):break
            train_indices=keep.ravel()
            rvec,tr=cv.solvePnPRefineLM(obj[train_indices],pix[train_indices],K,None,rvec,tr)
            rotation=cv.Rodrigues(rvec)[0]
        center=-rotation.T@tr
        if np.linalg.norm(center)>t['maximum_translation']:break
        projected=(X@rotation.T+tr.T)@K.T
        error=np.linalg.norm(projected[:,:2]/projected[:,2:]-pts[i,ids],axis=1)
        val=error[alive[i,ids]&~train]
        if i not in (0,last):test.extend(val.tolist())
        poses.append(dict(t=i/t['sample_rate'],center=center.ravel().round(8).tolist(),R=rotation.round(9).tolist(),inliers=len(keep),holdout_median_px=float(np.median(val)) if len(val) else None))
        observed.append(pts[i,ids][alive[i,ids]])
    if len(poses)!=len(pts) or not test or np.median(test)>t['triangulate_error']:
        save('pose-not-validated');return
    pixels=pts[0,ids];colors=rgb[pixels[:,1].astype(int),pixels[:,0].astype(int)]
    data.update(geometry=True,baseline_end_sample=last,world_units='one baseline, unknown absolute scale',landmarks=len(ids),median_parallax_deg=float(np.median(angles)),holdout_interior_px={'n':len(test),'median':float(np.median(test)),'p90':float(np.percentile(test,90))},median_endpoint_px=float(np.median(errors)),poses=poses)
    np.savez_compressed(out/'landmarks.npz',xyz=X,colors=colors,source_px=pixels,tracks=pts[:,ids],visible=alive[:,ids],landmark_ids=ids)
    save('relative-3d')
    print({k:data[k] for k in ['baseline_end_sample','landmarks','median_parallax_deg','holdout_interior_px']})
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--start',type=float,required=True);p.add_argument('--seconds',type=float,required=True)
    p.add_argument('--fov',type=float,required=True,help='Rectilinear horizontal FOV in degrees')
    p.add_argument('--source',required=True);p.add_argument('--credit',required=True);p.add_argument('--basis',required=True)
    p.add_argument('--config',type=Path,default=HERE.parent/'references'/'thresholds.json')
    p.add_argument('--exclude',type=Path,help='JSON array of polygons in normalized top-left image coordinates')
    args=p.parse_args()
    controls=json.loads((HERE.parent/'references'/'thresholds.json').read_text())
    controls.update(json.loads(args.config.read_text()))
    lo,hi=controls['field_of_view_range']
    if not 0<lo<args.fov<hi<180:p.error('Need a rectilinear field of view')
    if not all(math.isfinite(x) for x in (args.seconds,args.start,args.fov)):p.error('Use finite times and angles')
    if controls['holdout_stride']<=1 or any(not 0<controls[k]<=1 for k in ('minimum_geometry_fraction','minimum_pose_inliers','maximum_plane_fraction','base_fraction')):p.error('Check validation thresholds')
    if not 0<controls['clip'][0]<controls['clip'][1]:p.error('Invalid clipping planes')
    solve(args,controls)
