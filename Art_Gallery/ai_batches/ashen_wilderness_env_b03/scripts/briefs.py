from studies import *
import shutil,re
chosen=[2,1,1,2,2,2,2,2,3,3,1,2,2,2,3,3,2,2,1,3,1,2,1,2]
master=Path('D:/Projects/MA-artstd/design/art/pixel-art-asset-standard.md').read_text(encoding='utf8').split('PROJECT ART DIRECTION:')[1].split('```')[0]
prompt='PROJECT ART DIRECTION:'+master
rows=[]
for i,(s,desc,z) in enumerate(specs):
    n=name(i); v=chosen[i]; family=('DEADTREE_A_L' if i<4 else 'ROCK_A_M' if i<10 else 'STUMP_A_M' if i<12 else 'DEADGRASS_A_S' if i<14 else 'ROCK_A_M' if i<17 else 'RUINPILLAR_A_L')
    ref='MA_'+('PROP' if family.startswith('RUIN') else 'ENV')+'_ASH_'+family
    p=R/'process'/n; orig=p/'studies'/f'{v}.png'
    reject=R/'Rejected'/n;reject.mkdir(exist_ok=True,parents=True)
    for j in (1,2,3):
        if j!=v:shutil.copyfile(p/'studies'/f'{j}.png',reject/f'study-{j}.png')
    # The prompt's asset-description slot carries both the chosen construction and the biome lock.
    msg=re.sub(r'\[REPLACE PER ASSET[^\]]*\](?:, and 1–3 key identifying features\])?',lambda _: f'{n}. {desc}',prompt)
    msg=msg.split('ASSET DESCRIPTION:')[0]+'ASSET DESCRIPTION:\n'+n+'. '+desc+f' The first input is the approved rendering style reference ONLY. The second is the chosen silhouette thumbnail for this NEW object. Follow its broad proportions, improve natural anatomy, render visible top and side planes. Native visible extent about {z} pixels, chunky connected facets like the approved example. Single isolated sprite on transparent background; no ground, no cast shadow. Only Ashen subset #17171C #24232A #33313A #46434D #5B5761 #6A6470 #807985 #96909A #B0A6A0 #393027 #514033 #6C503A #826343 #9C8057'+(' #CE5D3E #FFC45C on live coals only' if i==20 else '')+'.\n\nFINAL QUALITY:'+prompt.split('FINAL QUALITY:')[1]
    (p/'prompt.txt').write_text(msg,encoding='utf8')
    rows.append(dict(name=n,description=desc,extent=z,study=v,ref=ref))
(R/'sources/briefs.json').write_text(json.dumps(rows,indent=2))

