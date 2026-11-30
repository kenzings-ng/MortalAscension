"""Reassemble the delivered PNGs and measure centred fixtures independently of generation."""
from pathlib import Path
import hashlib,json,io,itertools,zipfile
from collections import Counter
import cv2,numpy as np
from PIL import Image,ImageDraw
from terrain import R,RGB,dump,pairs,mats,cooled_lava
from standing_qa import load
def sheet():
    rows=load(R/'qa/tiles-audited.json')
    sprites=load(R/'export/standing/manifest.json')['assets']
    for test,w,h in [('black',148,146),('thumbnail',106,128),('anchor',160,161),('scene',210,150)]:
        s=Image.new('RGB',(6*w,5*h),'#aa9f96');d=ImageDraw.Draw(s)
        for i,a in enumerate(sprites):
            n=a['name'];im=Image.open(R/'qa/standing'/n/(test+'.png')).convert('RGBA')
            ratio=min(1,(w-6)/im.width,(h-18)/im.height)
            im=im.resize((round(im.width*ratio),round(im.height*ratio)),Image.Resampling.NEAREST)
            x=i%6*w+(w-im.width)//2;y=i//6*h+(h-16-im.height)
            s.paste(im,(x,y),im);d.text((i%6*w+2,i//6*h+h-15),n.split('_ASH_')[1],fill='#24232A')
        s.save(R/'qa'/('standing-'+test+'.png'))
    # Light/dark comparison strips in family order; always include the approved reference.
    for m in [r for r in sprites if r['master']]:
        group=[m]+[r for r in sprites if not r['master'] and r['reference']==m['name']]
        w=sum(max(100,r['size'][0]+8) for r in group); h=max(r['size'][1] for r in group)+22
        strip=Image.new('RGB',(w,h*2))
        for j,bg in enumerate(['#a8a19a','#25242b']):
            strip.paste(bg,(0,j*h,w,(j+1)*h));dx=0
            for r in group:
                im=Image.open(R/r['file']);cell=max(100,im.width+8)
                strip.paste(im,(dx+(cell-im.width)//2,j*h+h-22-im.height),im)
                ImageDraw.Draw(strip).text((dx+3,j*h+h-18),r['name'].split('_ASH_')[1],fill='#24232a' if j==0 else '#bdb7b1')
                dx+=cell
        strip.save(R/'qa'/('compare-'+m['name']+'.png'))
    for j in range(0,len(rows),20):
        entries=rows[j:j+20];s=Image.new('RGB',(5*160,4*179),'#282629');d=ImageDraw.Draw(s)
        for i,r in enumerate(entries):
            x=i%5*160;y=i//5*179;im=Image.open(R/r['grid3']).resize((154,154),Image.Resampling.NEAREST)
            s.paste(im,(x,y));d.text((x,y+155),r['name'].split('_ASH_')[-1],fill='#ddd5cc')
        s.save(R/'qa'/f'fixture-sheet-{j//20+1}.png')
    tests=mats+[a+'_'+b for a,b in pairs]
    s=Image.new('RGB',(4*256,2*277),'#24232a');d=ImageDraw.Draw(s)
    for j,k in enumerate(tests):
        s.paste(Image.open(R/f'qa/tests/{k}-8x8.png').resize((256,256),Image.Resampling.NEAREST),(j%4*256,j//4*277))
        d.text((j%4*256+5,j//4*277+258),k.replace('_',' / ').upper(),fill='#d4c7bc')
    s.save(R/'qa/terrain-overview.png')
    s=Image.new('RGB',(6*161,5*161),'#a8a19a');d=ImageDraw.Draw(s)
    for j,r in enumerate(sprites):
        im=Image.open(R/r['file']);im.thumbnail((147,135),Image.Resampling.NEAREST)
        x=j%6*161;y=j//6*161;s.paste(im,(x+(161-im.width)//2,y+136-im.height),im)
        d.text((x+3,y+140),r['name'].split('_ASH_')[-1],fill='#24232a')
    s.save(R/'qa/standing-overview.png')

def inspect():
    rows=load(R/'qa/tiles-audited.json');idx={r['name']:r for r in rows}
    arrays={k:np.asarray(Image.open(R/r['file'])) for k,r in idx.items()}
    def verify(names,w,canvas):
        h=len(names)//w;im=Image.open(R/canvas);actual=np.asarray(im)
        assert im.size==(64*w,64*h) and h*w==len(names)
        for j,n in enumerate(names):
            y,x=divmod(j,w);c=idx[n];pix=arrays[n];assert np.array_equal(pix,actual[64*y:64*y+64,64*x:64*x+64])
            for prev,horizontal in [(j-1,True),(j-w,False)]:
                if (horizontal and x==0) or (not horizontal and y==0):continue
                p=idx[names[prev]];other=arrays[p['name']]
                ca=c['corners'];pa=p['corners']
                assert ([pa[1],pa[3]]==[ca[0],ca[2]]) if horizontal else pa[2:]==ca[:2]
                ai,bi=(1,3) if horizontal else (2,0)
                assert p.get('edges',[0]*4)[ai]==c.get('edges',[0]*4)[bi]
                assert np.array_equal(other[:,-1],pix[:,0]) if horizontal else np.array_equal(other[-1,:],pix[0,:])
        return actual
    for r in rows:
        actual=verify(r['fixture_names'],3,r['grid3'])
        assert r['fixture_names'][4]==r['name']
        # Count a small colour island only if the full connected component is tiny
        # in the surrounding mosaic and intersects the centre tile.
        coded=actual[:,:,0].astype('uint32')*65536+actual[:,:,1].astype('uint32')*256+actual[:,:,2]
        total=0
        for c in np.unique(coded[64:128,64:128]):
            _,lab,st,_=cv2.connectedComponentsWithStats((coded==c).astype('uint8'),connectivity=8)
            ids=np.unique(lab[64:128,64:128]);total+=int((st[ids[ids!=0],4]<=2).sum())
        r['tiny_clusters']=total
    for f in (R/'qa/tests').glob('*.json'):
        cfg=load(f);w=int(len(cfg['tiles'])**.5)
        verify(cfg['tiles'],w,f.with_suffix('.png'))
        if cfg['corner_grid']:
            g=cfg['corner_grid']
            codes=[''.join(str(g[y+v][x+u]) for u,v in [(0,0),(1,0),(0,1),(1,1)]) for y in range(w) for x in range(w)]
            assert codes==[idx[n]['mask'] for n in cfg['tiles']]
            if w==8:assert len(set(codes))==16
    layout=load(R/'qa/layout.json');cells=layout['cells'];g=layout['corner_grid']
    for c in cells:
        x,y=c['x'],c['y']; cs=[g[y+v][x+u] for u,v in [(0,0),(1,0),(0,1),(1,1)]]
        assert len(set(cs))<=2 and cs==c['corners']==idx[c['tile']]['corners']
    verify([c['tile'] for c in cells],14,R/'qa/scene-ground.png')
    placements=load(R/'qa/placements.json');assert placements==sorted(placements,key=lambda p:(p['at'][1],p['at'][0]))
    canvas=Image.open(R/'qa/scene-ground.png').convert('RGBA')
    hazard=np.zeros((canvas.height,canvas.width),bool)
    for cell in cells:
        if 'lava' in cell['corners']:
            x,y=cell['x']*64,cell['y']*64
            if cell['mask'] is None:
                hazard[y:y+64,x:x+64]=True
            else:
                bits=cell['mask']
                d,ledge,*_=cooled_lava.geography(bits)
                ash='MA_TILE_ASH_ASHGROUND_'+chr(65+(int(bits,2)*3+1)%6)
                changed=np.any(arrays[cell['tile']]!=arrays[ash],axis=2)
                hazard[y:y+64,x:x+64]=(d>=-ledge-1.7)|changed
    for p in placements:
        assert p['paste']==[a-b for a,b in zip(p['at'],p['anchor_px'])]
        sprite=Image.open(R/p['file'])
        x,y=p['at']
        assert not hazard[y,x],p['name']
        footprint=Image.new('L',canvas.size)
        footprint.paste(sprite.getchannel('A'),tuple(p['paste']))
        assert not np.any((np.asarray(footprint)>0)&hazard),p['name']
        canvas.alpha_composite(sprite,p['paste'])
    assert canvas.convert('RGB').tobytes()==Image.open(R/'qa/scene.png').tobytes()
    assert {p.name for p in (R/'export/tiles').rglob('*.png')}=={r['name']+'.png' for r in rows}
    dump(R/'qa/tiles-audited.json',rows)
    print('verified',len(rows),'individual grids, 16 material/set grids, 140 cells,',len(placements),'placements')
    print('small island counts',Counter(r['tiny_clusters'] for r in rows))
    assert all(r['tiny_clusters']==0 for r in rows)
    revision_checks(rows,arrays,cells,placements,hazard)

def revision_checks(rows,arrays,cells,placements,hazard):
    archive=R/'Rejected/lava_v1'
    old_files=load(archive/'manifest.json')
    assert len(old_files)==104
    for old in old_files:
        assert hashlib.sha256((archive/old['file']).read_bytes()).hexdigest()==old['sha256'].lower()
    baseline=load(archive/'layout.json')
    assert baseline['corner_grid']==load(R/'qa/layout.json')['corner_grid']
    for old,new in zip(baseline['cells'],cells,strict=True):
        assert all(old[k]==new[k] for k in ('x','y','mask','corners'))
        if 'lava' not in new['corners']:
            assert old['tile']==new['tile']

    def stripe(im):
        crop=np.asarray(im)[:331,240:251]
        ink=np.all(crop==RGB[1],axis=2).any(axis=1)
        runs=[len(list(group)) for value,group in itertools.groupby(ink) if value]
        return dict(rows=int(ink.sum()),longest=max(runs,default=0),
                    crossings=[k for k in range(64,331,64) if ink[k-1] and ink[k]])
    fixture='qa/tests/scorched-8x8.png'
    with zipfile.ZipFile(R/'lava_v2/before-scorched.zip') as old:
        archived=load(R/'qa/terrain.json')
        scorched=[r for r in archived if 'scorched' in r['material']]
        changed=[r['name'] for r in scorched if old.read(r['file'])!=(R/r['file']).read_bytes()]
        same=[r['name'] for r in scorched if r['name'] not in changed]
        assert json.loads(old.read('qa/placements.json'))==placements
        old_audit=json.loads(old.read('qa/tiles-audited.json'))
        steady=[r for r in old_audit if 'scorched' not in r['material'] and 'lava' not in r['material']]
        assert all(hashlib.sha256((R/r['file']).read_bytes()).hexdigest()==r['sha256'] for r in steady)
        before=stripe(Image.open(io.BytesIO(old.read(fixture))))
        reference_ground=np.asarray(Image.open(io.BytesIO(old.read('qa/scene-ground.png'))))
    after=stripe(Image.open(R/fixture))
    # The archived stripe is a stack of aligned, interrupted strokes.
    assert not after['crossings'] and after['longest']<=12 and after['rows']<before['rows']
    ground=np.asarray(Image.open(R/'qa/scene-ground.png'))
    for c in cells:
        if not set(c['corners']) & {'lava','scorched'}:
            x,y=c['x']*64,c['y']*64
            assert np.array_equal(ground[y:y+64,x:x+64],reference_ground[y:y+64,x:x+64])

    bank=[r for r in rows if r['material']=='lava']
    shore=[r for r in rows if r['material']=='ash_lava']
    assert len(shore)==16 and len({r['mask'] for r in shore})==16
    heat_tiles={}
    for r in bank+shore:
        pix=arrays[r['name']]
        core=np.all(pix==RGB[15],axis=2)
        if core.any():
            assert r.get('detail')=='vent' or r.get('mask')=='1111'
            halo=cv2.dilate(core.astype('uint8'),np.ones((3,3),np.uint8)).astype(bool)&~core
            assert np.all(pix[halo]==RGB[14])
            heat_tiles[r['name']]=int(core.sum())
        if r.get('detail')=='fissures':
            assert np.all(pix==RGB[14],axis=2).sum()>=25
    field=np.asarray(Image.open(R/'qa/tests/lava-8x8.png'))
    def spots(pix):
        ink=np.all(pix==RGB[15],axis=2)
        _,_,_,centres=cv2.connectedComponentsWithStats(ink.astype('uint8'),connectivity=8)
        return [[round(x,1),round(y,1)] for x,y in centres[1:]]
    vents=spots(field)
    assert len(vents)==5 and all(len({p[i]//64 for p in vents})==5 for i in (0,1))
    assert all(len({round(p[i]%64) for p in vents})==5 for i in (0,1))
    pool=spots(ground)
    assert len(pool)==2
    layout=load(R/'qa/tests/lava-8x8.json')['tiles']
    ref=np.asarray(Image.open(R/'lava_v2/C/MA_TILE_ASH_LAVA_C.png'))
    evidence=dict(archive_checked=len(old_files),unchanged_other_tiles=len(steady),
                  scorched_changed=changed,scorched_unchanged=same,stripe_before=before,stripe_after=after,
                  hazard_pixels=int(hazard.sum()),prop_overlap_pixels=0,scene_vents=pool,field_vents=vents,
                  distinct_field_tiles=len(set(layout)),max_uses=max(Counter(layout).values()),
                  base_reference_delta=int((arrays['MA_TILE_ASH_LAVA_A']!=ref).any(2).sum()),
                  core_pixels_by_tile=heat_tiles,
                  field_orange_pixels=int(np.all(field==RGB[14],axis=2).sum()),
                  field_ember_pixels=int(np.all(field==RGB[15],axis=2).sum()))
    dump(R/'lava_v2/production-checks.json',evidence)
    scene=Image.open(R/'qa/scene.png')
    crop=scene.crop((384,0,832,320))
    crop.resize((896,640),Image.Resampling.NEAREST).save(R/'lava_v2/production-pool-2x.png')
    print('Revision checks passed.',before,'->',after,';',len(vents),'field vents,',len(pool),'scene vents')

if __name__=='__main__':
    import sys
    if (R/'lava_v3/manifest.json').exists():
        sys.path.insert(0,str(R/'lava_v3'))
        from checks import check
        check()
    else:
        from tile_audit import audit
        audit()
        inspect()
        sheet()
