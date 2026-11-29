"""Record host image inputs and their exact hashes before submission."""
from pathlib import Path
import hashlib
import json
from PIL import Image
root=Path(__file__).resolve().parent
peer=root.parent/'art_new'
for name in ('terrain_base','props_large','props_small','props_roadside'):
    if name=='terrain_base':
        paths=[peer/'terrain_base/tiles'/f'{m}-1.png' for m in ('grass','dirt','water','cobble')]
        sheet=Image.new('RGB',(256,64))
        for i,p in enumerate(paths):
            sheet.paste(Image.open(p),(i*64,0))
        ref=root/name/'style.png'
        sheet.resize((768,192),Image.Resampling.NEAREST).save(ref)
        refs=[ref,peer/'terrain_transitions/cobble_grass/atlas.png']
    else:
        size='large' if name=='props_large' else 'small'
        refs=[peer/'props_forest'/size/'sheet.png']
    prompt=root/'prompts'/f'{name}.txt'
    records=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [prompt,*refs]]
    plan=dict(route='Codex built-in image_gen',art_source='host_image',model_requested=None,
              estimateUsd=None,prompt=records[0],style_references=records[1:],
              raw_destination='source/generated.png', transparent_background=False)
    (root/name/'route-plan.json').write_text(json.dumps(plan,indent=2)+'\n')
