"""Validate every compatible ordered edge, pure endpoint and corner, then build centred fixtures."""
from terrain import *
from collections import Counter,defaultdict
from hashlib import sha256
def audit():
    records=json.loads((R/'qa/terrain.json').read_text());ims={};banks=defaultdict(list);tables=defaultdict(dict)
    for r in records:
        im=Image.open(R/r['file']); ar=np.array(im.convert('RGB'))
        assert im.size==(64,64) and im.mode=='RGB'
        r['sha256']=sha256((R/r['file']).read_bytes()).hexdigest()
        used=sorted({'#%02X%02X%02X'%tuple(v) for v in np.unique(ar.reshape(-1,3),axis=0)})
        assert set(used)<=set(HEX) and ('#FFC45C' not in used or 'lava' in r['material'])
        r['colours']=used;r['size']=[64,64];ims[r['name']]=ar
        if 'mask' in r:
            r['corners']=[(r['material_a'],r['material_b'])[int(b)] for b in r['mask']];tables[r['material']].setdefault(r['mask'],[]).append(r)
        else:r['corners']=[r['material']]*4;banks[r['material']].append(r)
    for pair,lookup in tables.items():
        assert set(lookup)=={f'{i:04b}' for i in range(16)}
        for bits in ['0000','1111']:
            rr=lookup[bits][0];src=banks[rr['corners'][0]][0];assert np.array_equal(ims[src['name']],ims[rr['name']])
    counters=Counter();fail=[]
    for a in records:
        own=ims[a['name']];corners=a['corners'];counts=Counter()
        for idx,(cy,cx) in enumerate([(0,0),(0,63),(63,0),(63,63)]):
            bank=banks[corners[idx]]
            phase=0
            if a['material'] in ('scorched','basalt') and any(a.get('edges',[])):
                top,_,bottom,_=a['edges']
                phase=[top//2,top%2,bottom//2,bottom%2][idx]
            if a['material']=='lava' and 'patch' in a:
                # Internal vertices belong to the connected patch. Every sample
                # there is checked against adjoining cells by the edge audit.
                h,w=cooled_lava.PATCHES[a['patch']][1::-1]
                x,y=a['cell']
                i,j=cooled_lava.ORDER[idx]
                if x+i in (0,w) or y+j in (0,h):
                    assert np.array_equal(own[cy,cx],ims[bank[0]['name']][cy,cx])
            elif a['material']=='lava':
                bit=(a['rock_code'] >> (3-idx)) & 1
                mf=next(r for r in bank if r.get('rock_code')==15*bit)
                assert np.array_equal(own[cy,cx],ims[mf['name']][cy,cx])
            else:
                mf=bank[20 if phase else 0]
                assert np.array_equal(own[cy,cx],ims[mf['name']][cy,cx]),(a['name'],idx)
        for b in records:
            other=ims[b['name']];oc=b['corners']
            for axis,legal,side,opposite in [('horizontal',(corners[1],corners[3])==(oc[0],oc[2]),own[:,-1],other[:,0]),('vertical',corners[2:]==oc[:2],own[-1],other[0])]:
                ai,bi=(1,3) if axis=='horizontal' else (2,0)
                if legal and a.get('edges',[0]*4)[ai]==b.get('edges',[0]*4)[bi]:
                    counts[axis]+=1;counters[axis]+=1
                    if not np.array_equal(side,opposite):fail.append([a['name'],b['name'],axis,int((side!=opposite).any(axis=1).sum())])
        a['legal_joins_checked']=dict(counts)
    report=dict(ordered_edges=dict(counters),failures=fail,pure_endpoints=8,corners_per_tile=4)
    dump(R/'qa/edges.json',report)
    if fail:raise ValueError(str(fail[:6]))
    directory=R/'qa/individual';directory.mkdir(exist_ok=True)
    for index,r in enumerate(records):
        rng=random.Random(3000+index);canvas=Image.new('RGB',(192,192))
        if 'mask' in r:
            cg=[[str(rng.randrange(2)) for _ in range(4)] for _ in range(4)]
            for bit,(xx,yy) in zip(r['mask'],[(1,1),(2,1),(1,2),(2,2)]):cg[yy][xx]=bit
            cells=[rng.choice(tables[r['material']][''.join(cg[j+v][i+u] for u,v in [(0,0),(1,0),(0,1),(1,1)])]) for j in range(3) for i in range(3)]
            cells[4]=r
        else:
            if r['material']=='lava':
                plan=cooled_lava.centred(banks['lava'],r,rng)
                cells=[plan[x,y] for y in range(3) for x in range(3)]
            elif r['material'] in ('scorched','basalt'):
                phase=grain_grid(3,3,rng,centre=(1,1,[int(v) for v in f'{max(0,banks[r["material"]].index(r)-5):04b}'] if any(r.get('edges',[])) else [0]*4))
                cells=[banks[r['material']][c+5 if c else rng.randrange(6)] for c in phase];cells[4]=r
            else:
                cells=[rng.choice(banks[r['material']]) for _ in range(9)];cells[4]=r
        assert cells[4]['name']==r['name']
        r['fixture_names']=[c['name'] for c in cells]
        for j,c in enumerate(cells):canvas.paste(Image.fromarray(ims[c['name']]),(j%3*64,j//3*64))
        path=directory/(r['name']+'.png');canvas.save(path);r['grid3']=path.relative_to(R).as_posix()
    dump(R/'qa/tiles-audited.json',records)
    print(report)
if __name__=='__main__':audit()


