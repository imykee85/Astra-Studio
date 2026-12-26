from kit import *
import car
sc = start(look='AgX - Medium High Contrast', exposure=-0.2)
world_sky(7, 25, strength=0.09, dust=2.0)
sun(7, 25, 3.2, (1, .62, .36))
road = Path([(0,-60,0),(4,-20,0),(0,20,0),(-14,60,1),(-10,110,3)])
def h(x,y):
    s = min(range(0,int(road.length),6), key=lambda s:(road.p(s).xy-Vector((x,y))).length)
    d = (road.p(s).xy-Vector((x,y))).length
    k = ease(prog(d,6,40))
    return road.p(s).z - .05 + k*(abs(fbm(x*.02,y*.02))*14 + fbm(x*.12,y*.12)*.8)
snow = mat_principled('Snow',(.75,.8,.88),.6)
ground(260,h,150,snow)
ribbon(road,7,mat_asphalt('Road',(.05,.05,.055)))
ribbon(road,.12,mat_principled('Line',(.7,.68,.6),.6),lift=.03)
clear=lambda x,y: min((road.p(s).xy-Vector((x,y))).length for s in range(0,int(road.length),6))>8
scatter([pine(seed=i) for i in range(3)], spread(160,(-70,70),(-40,120),h,clear,2),(.6,1.4),3,.04,.2)
scatter([rock(seed=i,mat=mat_rock('R',(.2,.19,.18),(.06,.06,.06))) for i in range(3)], spread(50,(-40,40),(-40,100),h,clear,5),(.3,1.2),4,.4,.2)
c = car.build_car()
car.set_light(c,'rear',14,1); car.set_light(c,'front',30,1)
dist=lambda f:40+f/24*16
follow(c['root'],road,dist,-2,last()+3,offset=1.7,lift=.02)
car.spin_wheels(c,-2,last()+3,dist(-2),dist(last()+3))
cam=camera(lens=38,fstop=4,focus=c['root'])
fly(cam,-2,last()+3,lambda f: road.p(dist(f)+15-7.5*ease(prog(f,1,last())))+road.side(dist(f))*(5.2-1.2*ease(prog(f,1,last())))+Vector((0,0,1.0)), lambda f: road.p(dist(f))+road.side(dist(f))*1.5+Vector((0,0,.7)))

rnd=random.Random(9)
flake=prim('ico','Flake',sub=1,r=.012); set_mat(flake,mat_principled('FlakeM',(.9,.93,1),.5)); flake.hide_render=True
for i in range(1400):
    s=rnd.uniform(40,dist(last())+22); o=bpy.data.objects.new(f'f{i}',flake.data); link(o)
    p=road.p(s)+road.side(s)*rnd.uniform(-9,9)+Vector((0,0,rnd.uniform(.2,6)))
    w=Vector((rnd.uniform(.2,1.2),rnd.uniform(-.6,.2),-rnd.uniform(.7,1.3)))
    for f in (-2,last()+3): o.location=p+w*(f/24); o.keyframe_insert('location',frame=f)
    set_interp(o,'LINEAR')
