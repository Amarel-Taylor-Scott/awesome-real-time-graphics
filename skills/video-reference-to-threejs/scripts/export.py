#!/usr/bin/env python3
"""Build a metric-free glTF camera and a local Three.js study from an accepted camera fit."""
import argparse,base64,hashlib,html,json,math,struct
from pathlib import Path
import numpy as np
import cv2 as cv
HERE=Path(__file__).resolve().parent
def faces(xy,points,size,opt):
    # Triangulate in the first camera. Bound edge length AND axial distance ratio.
    # Never close holes where there were no observations.
    div=cv.Subdiv2D((0,0,*size))
    def key(p):return tuple(np.around(p,3))
    lut={key(p):i for i,p in enumerate(xy)}
    for point in xy:
        try:div.insert(tuple(float(c) for c in point))
        except cv.error:continue
    raw=div.getTriangleList().reshape(-1,3,2)
    f=np.array([[lut.get(key(p),-1) for p in row] for row in raw],dtype=np.int32)
    if not f.size:return np.empty((0,3),dtype='<u4')
    f=f[(f>=0).all(axis=1)]
    tri=xy[f]
    valid=np.max(np.linalg.norm(tri-np.roll(tri,1,axis=1),axis=2),axis=1)<=opt['maximum_edge_px']
    depth=points[f,2]
    valid&=(np.max(depth,axis=1)/np.min(depth,axis=1))<=opt['maximum_depth_ratio']
    return np.ascontiguousarray(f[valid,::-1],dtype='<u4')
def controls(meas):
    flip=np.diag([1.,-1.,-1.])
    centers=[];quats=[];times=[]
    for pose in meas['poses']:
        t=pose['t'];R=flip@np.array(pose['R']).T@flip
        rot=cv.Rodrigues(R)[0].ravel()
        magnitude=np.linalg.norm(rot)
        quaternion=np.r_[rot*math.sin(magnitude/2)/max(magnitude,1e-12),math.cos(magnitude/2)]
        if quats and np.dot(quaternion,quats[-1])<0:quaternion=-quaternion
        centers.append(flip@pose['center']);quats.append(quaternion);times.append([t])
    return [np.array(a,dtype='<f4') for a in (times,centers,quats)]
def geometry(d,meas):
    with np.load(d/'landmarks.npz',allow_pickle=False) as file:
        x,y,c=file['xyz'],file['source_px'],file['colors']
    assert np.all(x[:,2]>0) and np.isfinite(x).all() and len(x)==meas['landmarks']
    f=faces(y,x,meas['analysis_size'],meas['thresholds'])
    positions=np.array(x*[1.,-1.,-1.],dtype='<f4')
    colors=c.astype('f')/255.
    linear=np.where(colors<=.04045,colors/12.92,((colors+.055)/1.055)**2.4).astype('<f4')
    return positions,linear,f
def project_check(d,meas,geo,rig):
    # Independently project the exported float32 rotations and centers. Compare in image pixels.
    with np.load(d/'landmarks.npz',allow_pickle=False) as file:
        xy,vis,ids=file['tracks'],file['visible'],file['landmark_ids']
    errors=[];offset=np.array(meas['analysis_size'])/2
    for i,(p,q) in enumerate(zip(*rig[1:])):
        if i in (0,meas['baseline_end_sample']):continue
        keep=vis[i]&(ids%meas['thresholds']['holdout_stride']==0)
        v=float(np.linalg.norm(q[:3]))
        r=cv.Rodrigues(q[:3]*(2*math.atan2(v,float(q[3]))/max(v,1e-12)))[0]
        pt=(geo[0][keep]-p)@r
        image=offset+pt[:,:2]/pt[:,2:]*[-meas['focal_px'],meas['focal_px']]
        errors.extend(np.linalg.norm(image-xy[i,keep],axis=1))
    report={'n':len(errors),'median':float(np.median(errors)),'p90':float(np.percentile(errors,90))}
    actual=meas['holdout_interior_px']
    if report['n']!=actual['n'] or not all(abs(report[k]-actual[k])<meas['thresholds']['projection_tolerance_px'] for k in ('median','p90')):raise ValueError('Coordinate export changed the fit')
    return report
def glb(path,meas,geo,rig,vfov):
    binary=bytearray();views=[];access=[]
    def add(arr,kind='VEC3',target=None):
        ind=len(views);s=arr.tobytes()
        view=dict(buffer=0,byteOffset=len(binary),byteLength=len(s))
        if target:view['target']=target
        views.append(view)
        acc=dict(bufferView=ind,componentType=5125 if arr.dtype==np.dtype('<u4') else 5126,count=len(arr),type=kind)
        if arr.dtype.kind=='f':
            acc.update(min=arr.min(0).tolist(),max=arr.max(0).tolist())
        access.append(acc);binary.extend(s)
        return ind
    w,h=meas['analysis_size'];zmin,zmax=meas['thresholds']['clip']
    pos,color,face=geo
    attrs=dict(POSITION=add(pos,target=34962),COLOR_0=add(color,target=34962))
    sub=dict(attributes=attrs,mode=4 if face.size else 0,material=0)
    primitives=[sub]
    if face.size:
        sub['indices']=add(face.reshape(-1),'SCALAR',34963)
        isolated=np.setdiff1d(np.arange(len(pos),dtype='<u4'),np.unique(face))
        if isolated.size:
            primitives.append(dict(attributes=attrs,mode=0,material=0,indices=add(isolated,'SCALAR',34963)))
    k=add(rig[0],'SCALAR');anim=dict(name='Camera path',channels=[],samplers=[])
    for i,(part,typ) in enumerate([('translation','VEC3'),('rotation','VEC4')]):
        anim['samplers'].append(dict(input=k,output=add(rig[i+1],typ),interpolation='LINEAR'))
        anim['channels'].append(dict(sampler=i,target=dict(node=1,path=part)))
    camera=dict(type='perspective',perspective=dict(yfov=vfov,aspectRatio=w/h,znear=zmin,zfar=zmax))
    asset=dict(version='2.0',generator='video-reference-to-threejs',extras={k:meas[k] for k in ('source','credit','sha256','world_units','start_s','fov_x_degrees_assumed')})
    doc=dict(asset=asset,scene=0,scenes=[dict(nodes=[0,1])],nodes=[dict(name='Survey',mesh=0),dict(name='Tracked camera',camera=0)],cameras=[camera],animations=[anim],extensionsUsed=['KHR_materials_unlit'],materials=[dict(doubleSided=True,extensions={'KHR_materials_unlit':{}})],meshes=[dict(primitives=primitives)],buffers=[dict(byteLength=len(binary))],bufferViews=views,accessors=access)
    text=json.dumps(doc,separators=(',',':'),allow_nan=False).encode();text+=b' '*((-len(text))%4)
    content=b'glTF'+struct.pack('<III4s',2,28+len(text)+len(binary),len(text),b'JSON')+text+struct.pack('<I4s',len(binary),b'BIN\0')+binary
    path.write_bytes(content)
    return hashlib.sha256(content).hexdigest()
def encode(b):return base64.b64encode(b).decode('ascii')
def inline(vendor,controls=True):
    # Local, trusted copy of Three.js only. Include the upstream license.
    core='three-local-core'
    # npm's r188 build ships the plain pair. Keep the older pair when both exist.
    for suffix in ('.min.js', '.js'):
        module_file='three.module'+suffix
        core_file='three.core'+suffix
        if (vendor/module_file).is_file() and (vendor/core_file).is_file():
            break
    else:
        raise FileNotFoundError('Supply a complete Three.js pair from the same release: '
                                'three.module.js + three.core.js or three.module.min.js + three.core.min.js')
    names={'three':module_file,core:core_file}
    if controls:names['orbit']='OrbitControls.js'
    modules={}
    for name,file in names.items():
        script=(vendor/file).read_text(encoding='utf-8')
        if name=='three':
            relative='./'+core_file
            if relative not in script:
                raise ValueError(f'{file} must import {relative}. Use the original paired build files.')
            script=script.replace(relative,core)
        modules[name]='data:text/javascript;base64,'+encode(script.encode())
    license=(vendor/'LICENSE').read_text(encoding='utf-8')
    return '<!--\n'+html.escape(license)+'\n-->\n<script type="importmap">'+json.dumps({'imports':modules})+'</script>'
def export(d,vendor,title,out):
    m=json.loads((d/'measurement.json').read_text())
    if m.get('status')!='relative-3d' or not m.get('geometry'):raise ValueError('No accepted relative geometry in this shot. Use the measured image motion only.')
    defaults=json.loads((HERE.parent/'references'/'thresholds.json').read_text())
    m['thresholds']={**defaults,**m['thresholds']}
    geo=geometry(d,m);rig=controls(m)
    projection=project_check(d,m,geo,rig)
    w,h=m['analysis_size'];fov=2*math.atan(h/(2*m['focal_px']))
    opts=m['thresholds']
    # A missing viewer dependency must leave the requested output path reusable.
    modules=inline(vendor) if vendor else None
    out.mkdir(exist_ok=False,parents=True)
    glb_hash=glb(out/'camera.glb',m,geo,rig,fov)
    data=dict(title=title,source=m['source'],credit=m['credit'],start=m['start_s'],clip=opts['clip'],aspect=w/h,hfov=m['fov_x_degrees_assumed'],vfov=math.degrees(fov),check=projection,cam=[np.hstack(row).tolist() for row in zip(*rig)],vertices=len(geo[0]),triangles=len(geo[2]),glb_sha256=glb_hash)
    (out/'projection.json').write_text(json.dumps(data,indent=2,allow_nan=False))
    if vendor:
        data['arrays']=[encode(a.tobytes()) for a in geo]
        text=(HERE.parent/'references'/'viewer.html').read_text().replace('<!--MODULES-->',modules).replace('__SURVEY__',json.dumps(data,ensure_ascii=True,allow_nan=False).replace('<','\\u003c'))
        (out/'index.html').write_text(text)
    print({k:data[k] for k in ('vertices','triangles','check','glb_sha256')})
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('measurement_dir',type=Path);parser.add_argument('output_dir',type=Path)
    parser.add_argument('--three',type=Path,help='Trusted local Three.js files. Omit to write only GLB and JSON.')
    parser.add_argument('--title',default='Camera study')
    a=parser.parse_args()
    export(a.measurement_dir,a.three,a.title,a.output_dir)
