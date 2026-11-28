import os
from pathlib import Path
import numpy as np, subprocess, sys,json
from PIL import Image
root=Path(__file__).parent
base=root.parent/'terrain_base/tiles'
descriptions={'grass_dirt':'ragged grass edge, a few scattered blades and dirt flecks','grass_water':'a very narrow damp earthy bank of muted shadow, drooping grass and a few small bright foam pixels','cobble_grass':'chipped paving stones and grass pushing into the joints'}
for pair,desc in descriptions.items():
    p=root/pair
    a,b=pair.split('_')
    refs=[base/f'{mat}-{v}.png' for mat in [a,b] for v in [1,2,3]]
    y,x=np.indices((128,128))
    tex=[np.asarray(Image.open(f).convert('RGB'))[y%64,x%64] for f in [refs[0],refs[3]]]
    guide=np.where(((x-63.5)**2+(y-63.5)**2<37**2)[:,:,None],tex[1],tex[0])
    g=p/'reference-layout.png'
    Image.fromarray(guide).resize((768,768),Image.Resampling.NEAREST).save(g)
    msg=f'Edit image 1, a 128x128 logical pixel top-down game terrain swatch at 6x zoom. Keep a circular patch of {b} centered at (63.5,63.5) with radius 37 logical pixels in a uniform surrounding field of {a}. Keep the silhouette within two logical pixels of its original position all the way around. Paint a finely detailed 3-5 logical pixel wide transition band following that circle: {desc}. Preserve EXACTLY the colors, pixel size, pattern density, upper-left lighting and overhead camera of the supplied approved terrain tiles. Images 2-4 show {a}; images 5-7 show {b}. Crisp square pixels without blur, no new colors, no perspective or extruded cliff, no objects, no typography, no borders. Single square edge-to-edge texture.'
    (p/'prompt.txt').write_text(msg+'\n')
    cmd=[sys.executable,str(Path(os.environ.get('CODEX_HOME', str(Path.home()/'.codex')))/'skills/generate2dmedia/scripts/route_media.py'),'image','--route','codex-cli','--prompt-file',str(p/'prompt.txt'),'--project-dir',str(p),'--out-dir',str(p/'source-cli')]
    for f in [g]+refs: cmd+=['--reference',str(f)]
    cmd+=['--size','1024x1024']
    (p/'route-command.json').write_text(json.dumps(cmd,indent=2))
    with (p/'route-plan.json').open('w') as out: subprocess.run(cmd+['--dry-run'],stdout=out,check=True)
