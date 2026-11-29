from pathlib import Path
from PIL import Image, ImageDraw
from math import hypot

ROOT = Path(__file__).resolve().parents[1]
NAMES = ['MA_ENV_ASH_DEADTREE_A_L','MA_ENV_ASH_ROCK_A_M','MA_ENV_ASH_DEADGRASS_A_S','MA_ENV_ASH_STUMP_A_M','MA_PROP_ASH_RUINPILLAR_A_L']
REASONS = ['The low left elbow balances the rising fork above an offset root fan.', 'The high left shoulder and long falling back give the basalt a clear wedge profile.', 'The swept blades share one low crown and leave open gaps between their tips.', 'A tall broken back lip gives the squat root flare a distinctive profile.', 'The sheared crown interrupts a narrow shaft above a broad stepped plinth.']
def make(k,v):
    im=Image.new('RGBA',(160,180))
    d=ImageDraw.Draw(im)
    def poly(p): d.polygon(p, fill='black')
    def limb(nodes):
        left,right=[],[]
        for i,(x,y,r) in enumerate(nodes):
            a=nodes[max(0,i-1)]; b=nodes[min(i+1,len(nodes)-1)]
            dx=b[0]-a[0]; dy=b[1]-a[1]; n=hypot(dx,dy)
            left.append((x-dy*r/n,y+dx*r/n)); right.append((x+dy*r/n,y-dx*r/n))
        poly(left+right[::-1])
    if k==0:
        joint=[(84,83),(66,91),(90,110)][v]
        jx,jy=joint
        limb([(65,151,20),(67,126,15),(jx,jy,11),(jx-7,62+v*5,7),(88-v*12,40,5),(83-v*18,15+v*10,2)])
        for tip in [(22,158),(65,167),(110,157)]:
            limb([(69,131,12),((tip[0]+69)//2,149,7),(*tip,1)])
        limb([(jx,jy,8),(45,81+10*v,6),(28,67+9*v,4),(15,40+21*v,2)])
        limb([(jx-4,67+5*v,6),(104+v*8,59+10*v,4),(123+v*5,31+v*10,2)])
        limb([(jx,jy+7,6),(118,85+v*9,4),(140-v*15,61+v*10,2)])
        limb([(36,74+v*10,3),(39,54+v*10,1)])
        limb([(108+v*6,54+v*8,3),(106+v*9,42+v*7,1)])
    elif k==1:
        poly([[(10,112),(24,74),(51,51),(75,48),(117,64),(147,95),(137,117),(77,132),(38,127)],[(18,109),(31,62),(72,31),(97,38),(119,84),(144,92),(135,118),(72,137)],[(8,108),(22,90),(67,81),(76,67),(121,71),(148,107),(127,122),(44,128)]][v])
    elif k==2:
        for x,y,b in [[(25,93,48),(45,67,49),(71,44,53),(109,47,59),(138,72,62),(126,95,67)],[(12,79,54),(28,44,58),(63,31,63),(91,57,64),(109,89,65)],[(30,88,52),(52,77,56),(91,75,62),(140,56,64),(137,87,65)]][v]:
            limb([(b,135-(b%5),6),((x+b)//2-3,(y+135)//2-8,4),(x,y,0.5)])
    elif k==3:
        crown=[[(45,51),(58,65),(69,39),(78,63),(108,70)],[(45,67),(59,68),(79,76),(106,38),(112,55)],[(37,68),(54,42),(64,49),(75,82),(101,63)]][v]
        poly([(13,145),(37,123)]+crown+[(113,121),(143,144),(110,140),(85,154),(64,147),(37,154),(46,137)])
    else:
        crown=[[(59,20),(74,16),(82,34),(91,30),(107,49)],[(56,58),(68,66),(84,48),(104,49)],[(56,34),(68,21),(74,47),(85,41),(96,16),(106,18)]][v]
        poly([(30,136),(48,127),(48,119),(59,112)]+crown+[(105,114),(115,119),(115,126),(134,136),(134,146),(82,167),(30,147)])
    return im
if __name__=='__main__':
    sheet=Image.new('RGB',(5*160,3*180),'#b4b0ae')
    for k,name in enumerate(NAMES):
        folder=ROOT/name/'silhouettes'; folder.mkdir(parents=True,exist_ok=True)
        for v in range(3):
            im=make(k,v); im.save(folder/f'{chr(65+v)}.png')
            sheet.paste(im,(k*160,v*180),im)
    sheet.save(ROOT/'sources'/'shape-studies.png')
