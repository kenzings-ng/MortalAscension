"""Native shape studies and production briefs. Coordinates use a 100-unit sketch pad."""
from pathlib import Path
import math,json
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
specs=[
('DEADTREE_B_L','Tall thin lightning-stripped snag, fork high on an angular upright stem, one short low crook, broad fluted foot.',200),
('DEADTREE_C_L','Broken low crown, heavy splintered central trunk with one surviving horizontal elbow to the left; long claw roots.',135),
('DEADTREE_D_L','Severely left-leaning charcoal tree with an arched knee, hooked branch, offset bracing roots.',172),
('DEADTREE_E_L','Two burnt trunks sharing an open V-shaped crotch, one blunt and one taller with crooked branching.',190),
('ROCK_B_M','Broad flat table of fractured basalt with a thin lower ledge, shallow layers along one end.',88),
('ROCK_C_M','Single narrow tilted basalt tooth, two unequal planes meet a chipped point, wide grounded heel.',82),
('ROCK_D_S','Pair of squat adjoining basalt knuckles, separated by one deep cleft; smaller low right shoulder.',47),
('ROCK_E_M','Long low blade of shale protruding horizontally, acute right tip and two coarse bedding planes.',94),
('ROCK_F_M','Blunt blocky basalt erratic with missing wedge at its top-right corner and a jagged foot.',86),
('ROCK_G_S','Compact angular scree fan, three overlapping chips of unequal size, fan widens towards left.',46),
('STUMP_B_M','Short hollow charcoal stump with a wide open elliptical burnt rim, near side chipped and broad low spreading roots.',86),
('STUMP_C_M','Broken narrow upright trunk remnant split into two unequal splinters, blade-like back wall, two sweeping basal roots.',94),
('DEADGRASS_B_S','Compact upright tuft of dry ochre sedge, bent central seed head, blades spring from one crown; four broad blades.',43),
('DEADGRASS_C_S','Low splayed tussock of six dry ribbon blades drooping over both sides of a common crown; short central spear.',47),
('DEBRIS_A_S','Cluster of two broken charred sticks crossed at a shallow angle on one grey flake; one splintered tip.',48),
('DEBRIS_B_S','Small spill of three chipped basalt masonry shards, one long squared edge, chips huddled tightly.',47),
('DEBRIS_C_S','A scorched broken iron hoop fragment lying over a short squared wooden offcut, partial crescent clearly open.',49),
('BROKENWALL_A_L','Short broken masonry wall of three staggered courses, rising stepped left return, weathered coping, sheared right end. No vegetation.',144),
('FALLENCOLUMN_A_M','Fallen fluted ancient column drum across the ground on a diagonal, broken polygonal end toward lower left, two broken ribs.',108),
('ALTARSTONE_A_M','Small squat ancient altar with a chipped asymmetric rectangular offering slab, narrow waist and stepped plinth. Empty bare top, no carvings.',96),
('BRAZIER_A_M','Timeworn flared iron fire bowl on three splayed feet, open elliptical lip, handful of glowing orange coals with two amber hot spots. No flame or smoke.',86),
('PALISADE_A_M','Collapsed charcoal palisade fragment with three uneven split stakes, two standing and one tipped, rough cross brace and old binding.',108),
('CARTWRECK_A_L','Ancient charred wooden handcart collapsed on one large broken spoke wheel, low tilted open box, two short broken shafts extend left.',151),
('WAYMARKER_A_M','Weathered crooked timber post with one cracked arrow-shaped blank plank on top, bare wood face and a chipped stone at the foot. No writing, letters, glyphs or markings.',88)
]
ROCKS=[
[(8,58),(16,42),(49,31),(80,35),(93,46),(87,58),(91,65),(60,73),(26,70)],
[(26,78),(31,53),(56,15),(66,12),(73,48),(68,68),(81,77),(49,85)],
[(10,67),(19,43),(38,33),(49,39),(55,57),(68,44),(83,49),(92,69),(74,76),(42,73),(28,79)],
[(6,67),(18,54),(43,50),(50,42),(81,38),(95,35),(81,61),(46,73),(17,74)],
[(13,67),(22,35),(46,23),(71,27),(68,37),(85,39),(90,65),(70,77),(43,71),(31,77)],
[(7,61),(23,41),(41,40),(52,48),(69,34),(89,46),(77,61),(88,65),(62,75),(39,71),(26,78)]]
def shape(i,v):
    im=Image.new('RGBA',(108,108));d=ImageDraw.Draw(im)
    def tr(x,y):
        return (round(5+x+(v-1)*(82-y)*.10),round(4+y))
    def poly(p):d.polygon([tr(*q) for q in p],fill='black')
    def limb(nodes):
        sides=[[],[]]
        for k,(x,y,w) in enumerate(nodes):
            a=nodes[max(k-1,0)];b=nodes[min(k+1,len(nodes)-1)]
            dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1
            for j,s in enumerate([-1,1]):sides[j].append((x+s*w*dy/l,y-s*w*dx/l))
        poly(sides[0]+sides[1][::-1])
    if i<4:
        trunks=[[(50,85,9),(52,67,5),(47,47,4),(55,25,3),(53,7,1)],[(53,84,15),(52,68,11),(58,48,8),(53,32,4),(58,24,1)],[(68,85,10),(64,65,8),(46,48,6),(31,31,4),(13,19,1)],[(48,84,12),(45,67,9),(35,47,6),(30,31,3),(36,14,1)]]
        T=trunks[i];limb(T);x=T[0][0]
        for tip in [(x-28-v*2,92),(x-6,96),(x+29,92)]:limb([(x,75,8),((tip[0]+x)/2,87,5),(*tip,.5)])
        limb([T[2],(T[2][0]-17, T[2][1]+2,3),(T[2][0]-25-v*3,T[2][1]-4,2),(T[2][0]-23-v*3,T[2][1]-14-v*3,.6)])
        if i==3:limb([(47,72,8),(60,53,6),(66,32,4),(60,23,2),(69,6,.5)])
        else:limb([T[3],(T[3][0]+11, T[3][1]-2,3),(T[3][0]+18+v*3, T[3][1]-10,1)])
        limb([T[1],(T[1][0]+14,54,3),(T[1][0]+22,52-v*3,1)])
    elif i<10:
        p=list(ROCKS[i-4]);p[2]=(p[2][0]+(v-1)*12,p[2][1]+(v-1)*13);p[-2]=(p[-2][0]+(v-1)*5,p[-2][1]);poly(p)
    elif i in (10,11):
        top=[(24,43),(34,38),(48,43),(64,47),(74,36),(78,57)] if i==10 else [(35,37),(38,24),(44,30),(49,52),(61,39),(71,11),(75,15)]
        top[1]=(top[1][0]-v*3,top[1][1]-v*4)
        poly([(7,88),(24,72)]+top+[(72,68),(90,86),(76,84),(60,76),(49,90),(39,81),(21,90),(29,77)])
    elif i in (12,13):
        for k,(tx,ty) in enumerate(([(24,50),(34,23),(45,31),(52,11),(77,26),(76,56)] if i==12 else [(5,66),(24,40),(34,49),(47,36),(74,54),(92,63)])):
            limb([(47+k,84,4),((tx+48)//2,(ty+84)//2-8-v*k,2.5),(tx+(v-1)*k,ty,1)])
    elif i==14:
        limb([(12,70,4),(43,61,4),(84,39-v*2,2)]);limb([(31,43,3),(54,60,3),(77+v*3,68,1)]);poly([(31,65),(47,52),(65,58),(54,71)])
    elif i==15:
        for ox,oy,s in [(5,12,0.58),(43,22+v*2,.45),(30,44,.4)]:poly([(ox+x*s,oy+y*s) for x,y in ROCKS[v%3]])
    elif i==16:
        poly([(17,64),(24,48),(45,44),(72,53),(64,69),(43,75)]);d.arc([tr(27,29),tr(84,66)],20,282+v*10,fill='black',width=5)
    elif i==17:poly([(5,62),(13,54),(14,32),(29,22-v*3),(49,31),(50,42),(65,48),(66,54+v*2),(82,56),(94,66),(91,77),(76,84),(15,72)])
    elif i==18:poly([(8,60),(20,49),(62,23+v*3),(80,24),(90,37),(86,51),(39,78),(22,81),(9,74)])
    elif i==19:poly([(9,43),(58,26),(90,39),(88,48),(75,53),(73,65),(83,69),(80,74),(43,85),(15,73),(16,66),(27,62),(26,54),(9,49-v)])
    elif i==20:
        poly([(14,37),(30,29),(63,28),(85,36),(81,48),(67,59),(58,63),(69,85),(65,87),(50,68),(45,86),(40,88),(40,66),(22,79),(18,78),(32,60),(23,54)])
        poly([(29,36),(37,24-v*3),(47,30),(54,22),(69,31),(73,38)])
    elif i==21:
        for x,y,w in [(17,30,10),(43,16+4*v,12),(68,42-v*4,11)]:poly([(x,80),(x-2,y+12),(x+3,y),(x+7,y+5),(x+w,y+2),(x+w+3,83)])
        limb([(9,55,4),(88,68,4)])
    elif i==22:
        poly([(23,42),(39,30),(75,35),(85,28+v*3),(90,48),(71,64),(40,62)])
        d.ellipse([tr(44,52),tr(71,81)],fill='black');limb([(54,59,5),(9,75,2)]);limb([(48,49,3),(5,61-v*3,1)])
    else:
        limb([(50,87,5),(53,53,5),(49,19,5)]);poly([(18,26),(65,17+v*2),(83,24),(71,35),(20,42)]);poly([(40,85),(51,79),(61,81),(68,90),(45,92)])
    return im
def name(i):return 'MA_'+('ENV' if i<17 else 'PROP')+'_ASH_'+specs[i][0]
if __name__=='__main__':
    sheet=Image.new('RGB',(6*161,12*56),'#aaa39d')
    for i,(short,desc,extent) in enumerate(specs):
        sub=R/'process'/name(i)/'studies';sub.mkdir(exist_ok=True,parents=True)
        for v in range(3):
            im=shape(i,v);im.save(sub/f'{v+1}.png')
            q=im.resize((52,52),Image.Resampling.NEAREST);sheet.paste(q,((i%6)*161+v*53,(i//6)*148+22),q)
        ImageDraw.Draw(sheet).text(((i%6)*161+2,(i//6)*148+76),short,fill='#24232A')
    sheet.save(R/'qa/studies.png')

