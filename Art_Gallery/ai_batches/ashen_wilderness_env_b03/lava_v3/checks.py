"""Read the delivered files back independently. No artwork is regenerated here."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageSequence

R=Path(__file__).resolve().parents[1]
D=R/'lava_v3'
GATES=['Camera','Tileability','Shape language','Pixel density','Clean clusters','Locked palette',
       'Upper-left lighting','Material read','Gameplay camera read','Designed variation','Ground pivot',
       'Alpha / opacity','Hard pixel edges','Artifact check','Scene style match']


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packed(im):
    a=np.asarray(im.convert('RGB'),np.uint32)
    return (a[:,:,0]<<16)+(a[:,:,1]<<8)+a[:,:,2]


def mosaic(grid,w,frames,t):
    return np.vstack([np.hstack([frames[k][t] for k in grid[j:j+w]]) for j in range(0,len(grid),w)])


def tiny(a):
    count=0
    for k in np.unique(a[64:128,64:128]):
        _,l,st,_=cv2.connectedComponentsWithStats((a==k).astype('uint8'),connectivity=8)
        ids=np.unique(l[64:128,64:128])
        count+=int((st[ids[ids!=0],4]<=2).sum())
    return count


def sides(a):
    return [a[0],a[:,-1],a[-1],a[:,0]]


def check():
    m=load(D/'manifest.json')
    terrain=load(R/'qa/terrain.json')
    idx={r['name']:r for r in terrain}
    new={r['name']:r for r in m['tiles']}
    errors=[]
    problems=defaultdict(set)
    metrics={}
    tally=Counter()
    def test(ok,msg,*names):
        if not ok:
            errors.append(msg)
            for n in names:
                problems[n].add(msg)

    pal=load(R/'sources/masters/palette-ash.json')
    ramp=pal['biome_accents']['lava_ramp']['colours']
    test(ramp==['#6E2A1E','#CE5D3E','#E8823A','#FFC45C','#FFE6A0'],'Incorrect lava ramp')
    molten=[int(c[1:],16) for c in ramp[1:]]
    allowed={int(c[1:],16) for c in sum(pal['core_subset'].values(),[])+ramp}
    dark=[int(c[1:],16) for c in [ramp[0],*pal['core_subset']['charcoal_and_ash'][:3]]]
    shore='MA_TILE_ASH_ASHLAVA_M'
    ash='MA_TILE_ASH_ASHGROUND_A'
    lava='MA_TILE_ASH_LAVA_A'
    frames={}
    corners={}
    palette_counts={}
    active_files=set()
    for n,r in idx.items():
        paths=r.get('frames',[r['file']])
        frames[n]=[]
        for p in paths:
            with Image.open(R/p) as im:
                test(im.mode=='RGB' and im.size==(64,64),n+' canvas or opacity',n)
                frames[n].append(packed(im))
        if n not in new:
            frames[n]*=4
        else:
            test(r==new[n] and len(paths)==4 and r['anchor_px']==[32,32],n+' manifest/anchor',n)
            test(all(Path(p).stem==f'{n}_F{i:02d}' for i,p in enumerate(paths,1)),n+' frame names',n)
            active_files.update(paths)
            used=np.unique(frames[n])
            palette_counts[n]=len(used)
            test(set(used)<=allowed,n+' off-palette',n)
        corners[n]=[r['material']]*4 if 'mask' not in r else [
            [r['material_a'],r['material_b']][int(b)] for b in r['mask']]
    test(active_files=={p.relative_to(R).as_posix() for p in (D/'tiles').rglob('*.png')},'Frame inventory mismatch')
    test({r['mask'] for r in new.values() if 'mask' in r}=={f'{i:04b}' for i in range(16)},'Wang mask inventory')

    # Build equivalence classes by ordered corner pair and the existing edge socket.
    # Each actual opposing pair is compared in every frame, including mixed-material sets.
    legal=defaultdict(list)
    ends=[(0,1),(1,3),(2,3),(0,2)]
    for n,r in idx.items():
        for side,(i,j) in enumerate(ends):
            key=(side,corners[n][i],corners[n][j],r.get('edges',[0]*4)[side])
            legal[key].append(n)
    # Equal border samples double an edge fragment. A two-pixel orphan
    # across a seam is possible only when both facing fragments are singletons.
    # At a shared vertex all four tiles already supply the same colour.
    singleton={}
    for n,fs in frames.items():
        for t,a in enumerate(fs):
            mask=np.zeros(a.shape,bool)
            for k in np.unique(a):
                _,labels,stats,_=cv2.connectedComponentsWithStats((a==k).astype('uint8'),connectivity=8)
                ids=np.flatnonzero(stats[1:,4]==1)+1
                if len(ids):
                    mask|=np.isin(labels,ids)
            singleton[n,t]=[side[1:-1] for side in sides(mask)]
    paired=set()
    for (side,a,b,port),left in legal.items():
        if side not in (1,2):
            continue
        right=legal[(side+2)%4,a,b,port]
        for u in left:
            for v in right:
                paired.add((side,u,v))
                for t in range(4):
                    if u in new or v in new:
                        tally[f'v3_joins_F{t+1:02d}']+=1
                        test(not (singleton[u,t][side] & singleton[v,t][(side+2)%4]).any(),
                             f'F{t+1:02d} two-pixel seam island {u} / {v}',u,v)
                    if not np.array_equal(sides(frames[u][t])[side],sides(frames[v][t])[(side+2)%4]):
                        test(False,f'F{t+1:02d} edge {side} {u} / {v}',u,v)
    def gridcheck(grid,w,tag):
        for i,n in enumerate(grid):
            if i%w:
                test((1,grid[i-1],n) in paired,tag+' incompatible horizontal at '+str(i),n)
            if i>=w:
                test((2,grid[i-w],n) in paired,tag+' incompatible vertical at '+str(i),n)

    legacy={r['name']:r for r in load(R/'qa/tiles-audited.json') if 'lava' not in r['material']}
    for n,r in legacy.items():
        test(digest(R/r['file'])==r['sha256'],n+' prior approved export digest')
        a=mosaic(r['fixture_names'],3,frames,0)
        test(np.array_equal(a,packed(Image.open(R/r['grid3']))) and tiny(a)==0,n+' approved fixture')
    for f in (R/'qa/tests').glob('*x*.json'):
        cfg=load(f)
        w=int(len(cfg['tiles'])**.5)
        gridcheck(cfg['tiles'],w,f.stem)
        if cfg['corner_grid']:
            g=cfg['corner_grid']
            for i,n in enumerate(cfg['tiles']):
                y,x=divmod(i,w)
                test(idx[n]['mask']==''.join(str(g[y+v][x+u]) for v in (0,1) for u in (0,1)),f.stem+' corner grid')
        test(np.array_equal(mosaic(cfg['tiles'],w,frames,0),packed(Image.open(f.with_suffix('.png')))),f.stem+' PNG fixture')
    for n,r in new.items():
        fs=frames[n]
        grid=m['fixtures'][n]
        test(grid[4]==n,n+' fixture centre',n)
        gridcheck(grid,3,n)
        islands=[tiny(mosaic(grid,3,frames,t)) for t in range(4)]
        test(max(islands)==0,n+' tiny islands '+str(islands),n)
        test(np.array_equal(mosaic(grid,3,frames,0),packed(Image.open(D/'fixtures'/(n+'.png')))),n+' fixture image',n)
        steps=[int((fs[t]!=fs[(t+1)%4]).sum()) for t in range(4)]
        if n==shore+'0000':
            test(not any(steps),n+' moving ash',n)
        else:
            # Wrap must be a regular, nonzero phase step, of comparable size to the other three.
            test(min(steps)>0 and .55*np.median(steps[:3])<=steps[3]<=1.65*np.median(steps[:3]),
                 n+' uneven frame wrap '+str(steps),n)
        if 'mask' in r:
            fixed=~np.isin(fs[0],molten)
            for f in fs:
                test(np.array_equal(~np.isin(f,molten),fixed) and np.array_equal(f[fixed],fs[0][fixed]),n+' static shore',n)
                ashmask=np.isin(f,np.unique(frames[ash][0]))
                test(np.array_equal(f[ashmask],frames[ash][0][ashmask]),n+' changed ash sample',n)
        if r.get('mask') not in (None,'1111','0000'):
            fixture=mosaic(grid,3,frames,0)
            ash_side=np.isin(fixture,np.unique(frames[ash][0]))
            skin=np.isin(fixture,dark)
            contact=(np.isin(fixture,molten) & cv2.dilate(skin.astype('uint8'),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))).astype(bool))[64:128,64:128]
            distance=cv2.distanceTransform((~ash_side).astype('uint8'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)[64:128,64:128]
            widths=np.floor(distance[contact]-.5).astype(int)
            test(len(widths)>0 and widths.min()>=2 and widths.max()<=5,n+' lip width',n)
            for width,count in Counter(widths.tolist()).items():
                tally[f'lip_{width}px_samples']+=count
        pure='mask' not in r or r['mask']=='1111'
        melt=[int(np.isin(f,molten).sum()) for f in fs] if pure else []
        crust=[int(np.isin(f,dark).sum()) for f in fs] if pure else []
        if pure:
            test(min(melt)>=.75*4096 and max(crust)<=.10*4096,n+' interior coverage',n)
        metrics[n]=dict(colours=palette_counts[n],tiny=islands,step_pixels=steps,molten_pixels=melt,crust_pixels=crust)
    for t in range(4):
        test(np.array_equal(frames[shore+'0000'][t],frames[ash][t]),'M0000 endpoint',shore+'0000')
        test(np.array_equal(frames[shore+'1111'][t],frames[lava][t]),'M1111 endpoint',shore+'1111')

    def verify_gif(path,expected,zoom):
        with Image.open(path) as im:
            test(im.n_frames==4 and im.info.get('loop')==0,path.name+' playback')
            for t,fr in enumerate(ImageSequence.Iterator(im)):
                original=expected[t].repeat(zoom,axis=0).repeat(zoom,axis=1)
                test(fr.info.get('duration')==m['frame_ms'] and np.array_equal(packed(fr),original),path.name+f' F{t+1:02d} decode')
    for key,grid in m['fields'].items():
        w=int(len(grid)**.5)
        gridcheck(grid,w,key)
        panels=[]
        for t in range(4):
            a=mosaic(grid,w,frames,t)
            test(np.array_equal(a,packed(Image.open(D/f'{key}_F{t+1:02d}.png'))),key+' per-frame PNG')
            panels.append(a)
        verify_gif(D/(key+'.gif'),panels,2)
    # Measure the motion of the animated component independently for each cut.
    # Subtract the four-frame temporal mean to suppress fixed features.
    field=np.array([np.asarray(Image.open(D/f'lava-8x8_F{i:02d}.png').convert('L'),dtype=np.float32)
                    for i in range(1,5)])
    moving=field-field.mean(0)
    drift=[]
    for t in range(4):
        old=moving[t,12:-12,12:-12]
        nxt=moving[(t+1)%4]
        _,dx,dy=max((float(np.mean(old*nxt[12+j:500+j,12+i:500+i])),i,j)
                    for i in range(-8,9) for j in range(-8,9))
        drift.append([dx,dy])
        test(dx>0 and dy>0,f'F{t+1:02d} field drift {dx},{dy}')
    verify_gif(D/'base-4x.gif',frames[lava],4)
    for z in [1,4]:
        test(np.array_equal(frames[lava][0].repeat(z,0).repeat(z,1),packed(Image.open(D/f'base-{z}x.png'))),'Base preview scale')

    layout=load(R/'qa/layout.json')
    baseline=load(R/'Rejected/lava_v2_C/layout.json')
    cells=layout['cells']
    test(layout['corner_grid']==baseline['corner_grid'] and len(cells)==140,'Scene lattice or size')
    for c,old in zip(cells,baseline['cells'],strict=True):
        test(all(old[k]==c[k] for k in ('corners','mask','x','y')) and corners[c['tile']]==c['corners'],'Scene material or position')
        if 'lava' not in c['corners']:
            test(c['tile']==old['tile'],'Scene changed approved tile')
    sceneplan=[c['tile'] for c in cells]
    gridcheck(sceneplan,14,'scene')
    placements=load(R/'qa/placements.json')
    test(placements==sorted(placements,key=lambda p:(p['at'][1],p['at'][0])),'Scene depth sort')
    scenes=[]
    overlap=0
    for t in range(4):
        ground=mosaic(sceneplan,14,frames,t)
        if t==0:
            test(np.array_equal(ground,packed(Image.open(R/'qa/scene-ground.png'))),'Scene ground F01')
        hazard=np.zeros_like(ground,bool)
        for c in cells:
            if 'lava' in c['corners']:
                x,y=c['x']*64,c['y']*64
                region=ground[y:y+64,x:x+64]
                hazard[y:y+64,x:x+64]=~np.isin(region,np.unique(frames[ash][0]))
        canvas=Image.fromarray(np.stack([(ground>>16)&255,(ground>>8)&255,ground&255],2).astype('uint8')).convert('RGBA')
        for p in placements:
            sprite=Image.open(R/p['file']).convert('RGBA')
            x,y=p['at']
            test(not hazard[y,x] and p['paste']==[v-a for v,a in zip(p['at'],p['anchor_px'])],p['name']+' pivot')
            footprint=Image.new('L',canvas.size)
            footprint.paste(sprite.getchannel('A'),tuple(p['paste']))
            overlap+=int(((np.asarray(footprint)>0)&hazard).sum())
            canvas.alpha_composite(sprite,p['paste'])
        scenes.append(packed(canvas))
    test(overlap==0,'Opaque prop pixels on hazard '+str(overlap))
    test(np.array_equal(scenes[0],packed(Image.open(R/'qa/scene.png'))),'Composited scene F01')
    verify_gif(D/'scene-anim.gif',scenes,1)
    verify_gif(D/'pool-2x.gif',[a[:320,384:832] for a in scenes],2)

    protected=load(D/'protected-sha256.json')
    for p,h in protected.items():
        test(digest(R/p)==h,'Protected file '+p)
    archive=R/'Rejected/lava_v2_C'
    previous=load(archive/'manifest.json')
    test(len(previous)==80,'C archive count')
    for r in previous:
        test(not (R/r['file']).exists() and digest(archive/r['file'])==r['sha256'],'Archive '+r['file'])
    visual_path=D/'visual-review.json'
    visual=load(visual_path) if visual_path.exists() else {}
    for n,r in metrics.items():
        statuses=['unchecked']*15
        for i in (4,5,10,11,12,13):
            statuses[i]='pass' if not problems[n] else 'fail'
        for i in (0,1,2,3,6,7,9,14):
            if n in visual and visual[n].get('frames_sha256')==[digest(R/p) for p in new[n]['frames']]:
                statuses[i]=visual[n].get(GATES[i],'unchecked')
        if problems[n]:
            statuses[1]='fail'
        r.update(gates=statuses,score=statuses.count('pass'))
    result=dict(assets=metrics,criteria=GATES,failures=errors,counts=dict(tally),protected_files=len(protected),
                style_C_archived=len(previous),prop_count=len(placements),prop_overlap_pixels=overlap,
                drift=drift,all_joins_per_axis=dict(Counter(side for side,_,_ in paired)),field_distinct=len(set(m['fields']['lava-8x8'])),field_max_uses=max(Counter(m['fields']['lava-8x8']).values()))
    (D/'checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(f'{len(new)} logical tiles / {len(active_files)} frames. {len(errors)} check failures.')
    for msg in errors[:35]:
        print(msg)
    if errors:
        raise SystemExit(1)
    if any(r['score']<13 for r in metrics.values()):
        print('Visual gate incomplete or below 13/15.')
        raise SystemExit(2)


if __name__=='__main__':
    check()

