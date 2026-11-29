"""Build the native, palette-limited sprites from the preserved ImageGen originals."""
import json
from collections import Counter
from functools import lru_cache
from PIL import Image, ImageColor, ImageDraw
from silhouettes import NAMES, ROOT

HEX = '17171C 24232A 33313A 46434D 5B5761 6A6470 807985 96909A B0A6A0 C4B9AB 393027 514033 6C503A 826343 9C8057 4C2429 762C32 A23D37 CE5D3E E79455'.split()
RAMPS = [[0,1,2,3,4,5,6,7,10,11,12,13],[0,1,2,3,4,5,6,7],[1,2,4,5,6,10,11,12,13,14],[0,1,2,3,4,5,6,7,10,11,12,13],[0,1,2,3,4,5,6,7,8]]
CLEAR=(0,0,0,0)
def components(im, by_colour):
    pts=im.load()
    unseen={(x,y) for y in range(im.height) for x in range(im.width) if pts[x,y][3]}
    while unseen:
        start=unseen.pop(); stack=[start]; group=[start]
        while stack:
            x,y=stack.pop()
            for dx,dy in ((-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1)):
                q=x+dx,y+dy
                if q in unseen and (not by_colour or pts[q]==pts[start]):
                    unseen.remove(q); stack.append(q); group.append(q)
        yield group

def simplify(im):
    p=im.load()
    groups=sorted(components(im,False),key=len,reverse=True)
    for g in groups[1:]:
        for q in g: p[q]=CLEAR
    for _ in range(6):
        changes=0
        for g in list(components(im,True)):
            if len(g)>2: continue
            nearby=Counter()
            for x,y in g:
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        c=p[x+dx,y+dy]
                        if c[3] and c!=p[x,y]: nearby[c]+=2 if dx*dy==0 else 1
            if nearby:
                for q in g: p[q]=nearby.most_common(1)[0][0]
                changes+=1
        if not changes: break
    return im

def build(i,name):
    folder=ROOT/name
    for sub in ['rejected','tests']: (folder/sub).mkdir(exist_ok=True)
    original=Image.open(ROOT/'sources'/f'{name}.png').convert('RGBA')
    mask=original.getchannel('A').point(lambda a:255 if a>=160 else 0)
    original=original.crop(mask.getbbox())
    extent=[196,96,48,90,184][i]
    w,h=[round(n*extent/max(original.size)) for n in original.size]
    miniature=original.resize((w,h),Image.Resampling.BOX)
    pad=[.07,.10,.12,.10,.075][i]
    W,H=[round(s/(1-2*pad)) for s in (w,h)]
    ox,oy=(W-w)//2,(H-h)//2
    im=Image.new('RGBA',(W,H))
    colors=[ImageColor.getrgb('#'+HEX[j]) for j in RAMPS[i]]
    @lru_cache(None)
    def snap(rgb):
        return min(colors,key=lambda c:sum(weight*(a-b)**2 for a,b,weight in zip(c,rgb,(2,3,2))))+(255,)
    for y in range(h):
        for x in range(w):
            *rgb,a=miniature.getpixel((x,y))
            if a>=144: im.putpixel((x+ox,y+oy),snap(tuple(rgb)))
    im.save(folder/'color-block.png')
    small=sum(len(g)<=2 for g in components(im,True))
    detached=len(list(components(im,False)))-1
    if small or detached: im.save(folder/'rejected'/'round-1.png')
    im=simplify(im)
    # Give the low elbow its second short spur. Its lit face joins the bark ribbon.
    if i==0:
        brush=ImageDraw.Draw(im)
        brush.polygon([(36,132),(39,126),(39,121),(37,115),(38,112),(42,118),(43,125),(42,133)], fill='#33313A')
        brush.polygon([(35,132),(38,125),(37,117),(38,115),(41,120),(41,125),(39,131)],fill='#5B5761')
        brush.polygon([(37,116),(37,112),(39,111),(40,115),(39,118)],fill='#6C503A')
    # Merge narrow interior mottling while keeping the original blade and root contours.
    if i in [0,3,4]:
        src=im.copy().load(); dest=im.load()
        for y in range(2,H-2):
            for x in range(2,W-2):
                if not src[x,y][3]: continue
                votes=Counter(src[x+dx,y+dy] for dx in (-1,0,1) for dy in (-1,0,1))
                c,num=votes.most_common(1)[0]
                if c[3] and num>=5 and votes[src[x,y]]<=2: dest[x,y]=c
    im=simplify(im)
    im.save(folder/'cluster-pass.png')
    return {'name':name,'small_clusters_round_1':small,'detached_groups_round_1':detached,'size':im.size,'bbox':im.getbbox()}

if __name__=='__main__':
    data=[build(i,n) for i,n in enumerate(NAMES)]
    (ROOT/'sources'/'cleanup-log.json').write_text(json.dumps(data,indent=2))
    print(data)
    sheet=Image.new('RGB',(760,250),'#999594')
    x=5
    for n in NAMES:
        im=Image.open(ROOT/n/'cluster-pass.png'); sheet.paste(im,(x,235-im.height),im); x+=im.width
    sheet.save(ROOT/'sources'/'cluster-review.png')
