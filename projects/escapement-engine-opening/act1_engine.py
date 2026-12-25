"""ACT I, engine version: camshaft, valves, pistons, timing chain, fly-through to a 6-spoke cam sprocket."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "lib"))
from common import *
import act1_kit as K
import act1_gears as G
from mathutils import Vector, Matrix
R90 = math.radians(90); TAU = math.tau
cos, sin = math.cos, math.sin

def mats(M):
    if 'alu' not in M:
        M['alu'] = K.mat_steel_x('CastAlu', (0.50, 0.51, 0.53), (0.32, 0.52), 3.0, 0.12, 0.7)
        M['iron'] = K.mat_steel_x('CastIron', (0.12, 0.115, 0.11), (0.35, 0.6), 4.0, 0.14, 0.5)
    return M

def emp(C, name, loc=(0, 0, 0), rot=(0, 0, 0)):
    e = empty(name, loc, C); e.rotation_euler = rot; return e

def P(o, par, loc=None):
    o.parent = par
    if loc is not None: o.location = loc
    return o

def cylx(C, name, r, L, loc, mat, par=None, rot=(0, R90, 0), bev=None):
    o = K.cyl(name, r, L, loc, rot=rot, coll=C, mat=mat, bev=bev, seg=48)
    if par: P(o, par)
    return o

def lobe(C, name, base_r, lift, th, mat, par, x, phase):
    pts = []
    for k in range(72):
        a = TAU * k / 72
        d = ((a - phase + math.pi) % TAU) - math.pi
        r = base_r + (lift * cos(d * 1.5) ** 2 if abs(d) < math.pi / 3 else 0)
        pts.append((r * cos(a), r * sin(a)))
    o = K.slab(name, pts, -th / 2, th / 2, C, mat, 0.035)
    o.rotation_euler = (0, R90, 0)
    return P(o, par, (x, 0, 0))

def camshaft(C, M, name, loc, rot=(0, 0, 0), length=4.0, s=1.0, n=6, w=0.0, N=60, phase=0.0):
    root = emp(C, name, loc, rot)
    spin = P(emp(C, name + 'sp'), root)
    cylx(C, name + 'sh', 0.13 * s, length, (0, 0, 0), M['steel_pol'], spin)
    for i in range(n):
        x = -length / 2 + (i + 0.6) * length / (n + 0.2)
        lobe(C, f'{name}l{i}', 0.27 * s, 0.22 * s, 0.17 * s, M['steel'], spin, x, phase + i * TAU / 4 + 0.4)
        cylx(C, f'{name}j{i}', 0.185 * s, 0.05 * s, (x + 0.16 * s, 0, 0), M['gold_pol'] if i % 3 == 0 else M['steel_pol'], spin)
    if w: K.spin_linear(spin, 0, 1, N, 0.0, w)
    return root

def helix(C, name, r, h, turns, wire, mat, par, loc):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = wire; cu.bevel_resolution = 6
    n = int(turns * 48); sp = cu.splines.new('POLY'); sp.points.add(n)
    for i in range(n + 1):
        a = TAU * turns * i / n
        sp.points[i].co = (r * cos(a), r * sin(a), h * i / n, 1)
    o = bpy.data.objects.new(name, cu); C.objects.link(o); o.data.materials.append(mat)
    return P(o, par, loc)

def valve(C, M, name, loc, s=1.0, keys=None, rot=(0, 0, 0)):
    root = emp(C, name, loc, rot)
    mv = P(emp(C, name + 'mv'), root)
    K.cyl(name + 'stem', 0.055 * s, 1.9 * s, (0, 0, 0.55 * s), coll=C, mat=M['steel_pol']).parent = mv
    K.cyl(name + 'head', 0.34 * s, 0.07 * s, (0, 0, -0.42 * s), coll=C, mat=M['steel'], seg=64).parent = mv
    K.cyl(name + 'neck', 0.13 * s, 0.12 * s, (0, 0, -0.34 * s), coll=C, mat=M['steel']).parent = mv
    K.cyl(name + 'ret', 0.2 * s, 0.08 * s, (0, 0, 1.33 * s), coll=C, mat=M['gold_pol'], seg=48).parent = mv
    K.cyl(name + 'tap', 0.15 * s, 0.22 * s, (0, 0, 1.55 * s), coll=C, mat=M['steel_pol'], seg=48).parent = mv
    helix(C, name + 'spr', 0.19 * s, 0.82 * s, 7, 0.026 * s, M['blued'], root, (0, 0, 0.48 * s))
    K.cyl(name + 'seat', 0.22 * s, 0.1 * s, (0, 0, 0.42 * s), coll=C, mat=M['alu']).parent = root
    for f, z in (keys or []):
        mv.location.z = z; mv.keyframe_insert('location', index=2, frame=f)
    return root

def rod(C, M, name, par, L, s):
    e = P(emp(C, name), par)
    o = K.slab(name + 'b', K.stadium((0, 0), (0, L), 0.19 * s, 0.11 * s), -0.06 * s, 0.06 * s, C, M['steel'], 0.02)
    o.rotation_euler = (R90, 0, R90); P(o, e)
    web = K.slab(name + 'w', K.stadium((0, 0.3 * s), (0, L - 0.2 * s), 0.055 * s, 0.04 * s), -0.075 * s, 0.075 * s, C, M['iron'], 0.012)
    web.rotation_euler = (R90, 0, R90); P(web, e)
    cylx(C, name + 'big', 0.2 * s, 0.15 * s, (0, 0, 0), M['gold_pol'], e)
    cylx(C, name + 'bigpin', 0.11 * s, 0.19 * s, (0, 0, 0), M['steel_dark'], e)
    cylx(C, name + 'sm', 0.12 * s, 0.14 * s, (0, 0, L), M['gold_pol'], e)
    return e

def piston(C, M, name, par, s):
    p = P(emp(C, name), par)
    K.cyl(name + 'body', 0.46 * s, 0.62 * s, (0, 0, 0.14 * s), coll=C, mat=M['alu'], bev=0.025 * s, seg=72).parent = p
    for i, z in enumerate((0.20, 0.29, 0.38)):
        K.ring_obj(name + f'r{i}', 0.452 * s, 0.474 * s, -0.018 * s, 0.018 * s, C, M['steel_pol'] if i != 1 else M['black_steel'], n=96, bev=0.004).parent = p
        bpy.data.objects[name + f'r{i}'].location = (0, 0, z * s)
    K.cyl(name + 'crown', 0.33 * s, 0.05 * s, (0, 0, 0.47 * s), coll=C, mat=M['steel_dark'], seg=64).parent = p
    cylx(C, name + 'boss', 0.15 * s, 0.98 * s, (0, 0, 0), M['steel_pol'], p)
    return p

def engine_bank(C, M, name, loc, rot=(0, 0, 0), s=1.0, n=4, N=60, w=0.14, phase=0.0):
    """crankshaft along X with rods and pistons, slider-crank motion."""
    root = emp(C, name, loc, rot)
    crank = P(emp(C, name + 'cr'), root)
    r, L, gap = 0.34 * s, 1.15 * s, 1.08 * s
    cylx(C, name + 'main', 0.13 * s, gap * n + 0.4 * s, (0, 0, 0), M['steel_pol'], crank)
    cyls = []
    for i in range(n):
        x = (i - (n - 1) / 2) * gap
        th0 = [0, math.pi, math.pi, 0][i % 4] + phase
        oy, oz = r * sin(th0), r * cos(th0)
        for k, dx in enumerate((-0.17 * s, 0.17 * s)):
            web = K.slab(f'{name}web{i}{k}', K.stadium((0, -0.2 * s), (0, r), 0.3 * s, 0.17 * s), -0.055 * s, 0.055 * s, C, M['iron'], 0.02)
            web.rotation_euler = (R90, 0, R90)
            h = P(emp(C, f'{name}h{i}{k}', (x + dx, 0, 0), (-th0, 0, 0)), crank)
            P(web, h)
        cylx(C, f'{name}pin{i}', 0.12 * s, 0.36 * s, (x, oy, oz), M['steel_pol'], crank)
        re = rod(C, M, f'{name}rod{i}', root, L, s)
        pi = piston(C, M, f'{name}pis{i}', root, s)
        cyls.append((x, th0, re, pi))
    for f in range(-2, N + 4):
        a = w * (f - 1)
        crank.rotation_euler.x = -a; crank.keyframe_insert('rotation_euler', index=0, frame=f)
        for x, th0, re, pi in cyls:
            t = a + th0
            y, z = r * sin(t), r * cos(t)
            zp = z + math.sqrt(L * L - y * y)
            re.location = (x, y, z); re.rotation_euler = (math.asin(y / L), 0, 0)
            pi.location = (x, 0, zp)
            re.keyframe_insert('location', frame=f); re.keyframe_insert('rotation_euler', frame=f); pi.keyframe_insert('location', frame=f)
    return root

def sprocket(C, M, name, loc, R, rot, w=0.0, N=60, spokes=6, teeth=None, mat=None, th=0.14, par=None):
    g = K.gear(name, teeth or int(R * 30), R, th, 'round', 'spokes', spokes=spokes, spoke_w=0.14 * R, rim_w=0.2 * R,
               hub=0.24 * R, coll=C, mat=mat or M['steel'])
    root = emp(C, name + 'e', loc, rot); P(root, par) if par else None
    P(g, root)
    if w: K.spin_linear(g, 2, 1, N, 0.0, w)
    cylx(C, name + 'hub', 0.14 * R, th * 1.7, (0, 0, 0), M['gold_pol'], root, rot=(0, 0, 0))
    for k in range(6):
        a = TAU * k / 6
        cylx(C, f'{name}bolt{k}', 0.035 * R, th * 2.1, (0.085 * R * cos(a), 0.085 * R * sin(a), 0), M['steel_dark'], root, rot=(0, 0, 0))
    return g

def chain(C, M, name, c1, r1, c2, r2, z, N=60, speed=0.02, pitch=0.16, th=0.06, par=None):
    """roller chain around two sprockets lying in the XY plane."""
    c1, c2 = Vector((*c1, 0)), Vector((*c2, 0)); d = c2 - c1; D = d.length; ang = math.atan2(d.y, d.x)
    beta = math.acos((r1 - r2) / D)
    pts = [c2 + r2 * Vector((cos(ang - beta + 2 * beta * i / 40), sin(ang - beta + 2 * beta * i / 40), 0)) for i in range(41)]
    pts += [c1 + r1 * Vector((cos(ang + beta + (TAU - 2 * beta) * i / 60), sin(ang + beta + (TAU - 2 * beta) * i / 60), 0)) for i in range(61)]
    pts.append(pts[0])
    cum = [0.0]
    for a, b in zip(pts, pts[1:]): cum.append(cum[-1] + (b - a).length)
    total = cum[-1]; n = int(total / pitch); pitch = total / n
    def at(s):
        s %= total
        i = 1
        while cum[i] < s: i += 1
        t = (s - cum[i - 1]) / max(cum[i] - cum[i - 1], 1e-6)
        return pts[i - 1].lerp(pts[i], t)
    src = {}
    for kind in (0, 1):
        lk = K.slab(f'{name}src{kind}', K.stadium((0, 0), (pitch, 0), pitch * 0.34, pitch * 0.34), -0.014, 0.014, C,
                    M['steel_pol'] if kind else M['steel_dark'], 0.006)
        src[kind] = lk.data; bpy.data.objects.remove(lk)
    pin = K.cyl(name + 'pin', pitch * 0.2, th * 2.5, (0, 0, 0), coll=C, mat=M['gold_pol'], seg=20); pm = pin.data; bpy.data.objects.remove(pin)
    items = []
    for i in range(n):
        e = P(emp(C, f'{name}{i}'), par) if par else emp(C, f'{name}{i}')
        off = th if i % 2 else th * 0.62
        for sgn in (-1, 1):
            o = bpy.data.objects.new(f'{name}{i}p{sgn}', src[i % 2]); C.objects.link(o); P(o, e, (0, 0, sgn * off))
        o = bpy.data.objects.new(f'{name}{i}pin', pm); C.objects.link(o); P(o, e)
        items.append(e)
    for f in range(1, N + 1, 1):
        for i, e in enumerate(items):
            s = i * pitch + speed * (f - 1)
            a, b = at(s), at(s + pitch)
            e.location = (a.x, a.y, z); e.rotation_euler = (0, 0, math.atan2(b.y - a.y, b.x - a.x))
            e.keyframe_insert('location', frame=f); e.keyframe_insert('rotation_euler', frame=f)

def cluster(C, M, name, loc, s, kind, N, rot=(0, 0, 0)):
    if kind == 0: camshaft(C, M, name, loc, rot, 3.2 * s, s, 4, 0.05, N)
    elif kind == 1: engine_bank(C, M, name, loc, rot, 0.75 * s, 4, N, 0.12)
    elif kind == 2:
        r = emp(C, name, loc, rot)
        sprocket(C, M, name + 'a', (0, 0, 0), 0.8 * s, (R90, 0, 0), 0.02, N, 6, par=r)
        sprocket(C, M, name + 'b', (1.55 * s, 0, 0.3 * s), 0.42 * s, (R90, 0, 0), 0.038, N, 5, par=r, mat=M['brass'])
    else:
        r = emp(C, name, loc, rot)
        for i in range(4):
            v = valve(C, M, f'{name}v{i}', ((i - 1.5) * 0.85 * s, 0, 0), s); P(v, r)

def warm_cool(C, tgt, key=260, rim=420, cool=130, d=3.0):
    t = Vector(tgt)
    for n, off, e, col, sz in (('wKey', (-d, -d, d * 0.8), key, (1.0, 0.68, 0.40), 1.4), ('wRim', (d, d * 0.5, d * 0.6), rim, (1.0, 0.76, 0.46), 0.7),
                               ('cFill', (d * 0.8, -d, -d * 0.6), cool, (0.45, 0.70, 1.0), 2.0), ('cTop', (-d * 0.3, d, d), cool * 1.6, (0.45, 0.72, 1.0), 2.5)):
        K.vol(light('AREA', n, t + Vector(off), energy=e, color=col, size=sz, coll=C, target=t), 0.05)

def backdrop(C, M, N, y=7.0, seed=3):
    rnd = random.Random(seed)
    for i in range(16):
        cluster(C, M, f'bg{i}', (rnd.uniform(-6, 6), y + rnd.uniform(0, 5), rnd.uniform(-3.2, 3.2)), rnd.uniform(0.9, 1.6), rnd.choice([0, 0, 2, 2, 3]), N,
                (0, rnd.uniform(-0.6, 0.6), rnd.uniform(-0.5, 0.5)))
    for x, z, col in ((-4, 2, (0.45, 0.75, 1.0)), (4.5, -1, (1.0, 0.62, 0.3))):
        K.vol(light('POINT', f'bgl{x}', (x, y + 2, z), energy=420, color=col, shadow_soft=1.0, coll=C), 0.7)

def setup(sid, **kw):
    sc, M, C = G.base(sid, **kw)
    mats(M)
    return sc, M, C, G.SL[sid]['render_frames']

def cam(sc, N, p0, p1, t0, t1, lens, fstop, focus=None):
    c = G.cam_basic('CamE', p0, t0, lens, fstop, focus or (Vector(p0) - Vector(t0)).length)
    G.key_cam(c, [(1, Vector(p0)), (N, Vector(p1))], [(1, Vector(t0)), (N, Vector(t1))])
    sc.camera = c

# ---- 1A: camshaft and timing sprocket out of darkness
def shot_1A():
    sc, M, C, N = setup('1A', fog=0.006)
    camshaft(C, M, 'hero', (0.9, 0.0, -0.1), (0, 0, math.radians(20)), 5.0, 1.7, 6, 0.02, N)
    sprocket(C, M, 'spr', (-1.75, -0.96, -0.1), 1.05, (R90, 0, math.radians(20 - 90) + R90), 0.012, N, 6, mat=M['brass'])
    camshaft(C, M, 'back', (-0.2, 1.9, 1.15), (0, 0, math.radians(-12)), 6.0, 1.3, 7, 0.015, N, 1.0)
    backdrop(C, M, N, 6.0, 4)
    warm_cool(C, (0, 0, 0), 150, 380, 90)
    K.haze('h', (0, 8, 0), (16, 9, 8), 0.1, (0.45, 0.7, 0.95), 0.6, 2.0)
    K.motes('m', 500, (0, 0, 0), (3, 3, 2), (0.001, 0.003), 1, C, M['mote'])
    cam(sc, N, (-2.6, -5.0, 1.0), (-1.9, -4.4, 0.8), (-0.5, 0, 0.05), (-0.25, 0, 0), 70, 1.8)

# ---- 1B: valves and springs, cam lobes pressing them
def shot_1B():
    sc, M, C, N = setup('1B', fog=0.004)
    for i in range(5):
        x = (i - 2) * 0.92
        lift = [(1, 0), (13, 0), (15, -0.2), (20, 0)] if i == 2 else [(1, -0.1 if i % 2 else 0), (N, 0 if i % 2 else -0.1)]
        valve(C, M, f'v{i}', (x, i * 0.04, 0), 1.0, lift)
    camshaft(C, M, 'cs', (0, 0.04, 1.94), (0, 0, 0), 5.4, 1.0, 5, 0.07, N)
    head = K.slab('head', K.stadium((-2.9, 0), (2.9, 0), 0.75, 0.75), -0.08, 0.08, C, M['alu'], 0.03); head.location = (0, 0.75, 0.32); head.rotation_euler = (R90, 0, 0)
    backdrop(C, M, N, 5.5, 7)
    warm_cool(C, (0, 0, 0.8), 140, 300, 90)
    K.haze('h', (0, 7, 1), (14, 8, 7), 0.09, (0.45, 0.7, 0.95), 0.6, 2.0)
    cam(sc, N, (-3.6, -7.9, 2.0), (-3.0, -7.6, 1.85), (0.0, 0, 0.95), (0.05, 0, 0.95), 60, 1.4)

# ---- 1C: pistons and crankshaft
def shot_1C():
    sc, M, C, N = setup('1C', fog=0.004)
    engine_bank(C, M, 'eng', (0, 0, -0.5), (0, 0, 0), 1.0, 4, N, 0.2, 0.55)
    backdrop(C, M, N, 6.0, 9)
    warm_cool(C, (0, 0, 0.3), 170, 380, 110)
    K.haze('h', (0, 7.5, 0), (14, 8, 8), 0.09, (0.45, 0.7, 0.95), 0.6, 2.0)
    K.motes('m', 300, (0, 0, 0.4), (3, 2, 2), (0.001, 0.0025), 2, C, M['mote'])
    cam(sc, N, (-4.6, -5.4, 1.5), (-4.1, -5.2, 1.3), (-0.2, 0, 0.25), (0.0, 0, 0.25), 70, 2.0)

# ---- 1D: lateral dolly along the timing chain, rack focus
def shot_1D():
    sc, M, C, N = setup('1D', fog=0.004)
    r = emp(C, 'plane', (0, 0, 0), (R90, 0, 0))
    a, b, c = (-2.0, -0.35), (0.35, 0.45), (2.7, -0.2)
    sprocket(C, M, 's1', (a[0], a[1], 0), 1.0, (0, 0, 0), 0.03, N, 6, mat=M['brass'], par=r)
    sprocket(C, M, 's2', (b[0], b[1], 0), 0.55, (0, 0, 0), 0.054, N, 5, par=r)
    chain(C, M, 'ch', a, 1.02, b, 0.57, 0.0, N, 0.035, 0.19, 0.085, r)
    sprocket(C, M, 's3', (c[0], c[1], -0.45), 0.9, (0, 0, 0), -0.03, N, 6, par=r)
    sprocket(C, M, 's4', (c[0] + 2.0, 0.6, -0.3), 0.7, (0, 0, 0), 0.04, N, 5, mat=M['brass'], par=r)
    chain(C, M, 'ch2', (c[0], c[1]), 0.92, (c[0] + 2.0, 0.6), 0.72, -0.42, N, 0.03, 0.19, 0.085, r)
    backdrop(C, M, N, 4.5, 12)
    warm_cool(C, (0, 0, 0), 150, 320, 90)
    K.haze('h', (0, 6, 0), (16, 8, 8), 0.09, (0.45, 0.7, 0.95), 0.6, 2.0)
    c_ = G.cam_basic('CamE', (-3.4, -4.6, 0.7), (-1.1, 0, 0), 75, 1.4, 5.0)
    G.key_cam(c_, [(1, Vector((-3.4, -4.6, 0.7))), (N, Vector((-1.6, -4.6, 0.6)))], [(1, Vector((-1.4, 0, 0))), (N, Vector((0.3, 0, 0.05)))])
    K.key_focus(c_, [(1, 4.6), (N, 5.2)])
    sc.camera = c_

# ---- 1E: same camera and timing as the original, engine parts instead of clockwork, ends on the 6-spoke sprocket
def shot_1E():
    count = [0]
    def chain_stub(C, M, specs, fr, N, rate0, name='g', phase0=0.0, keys=True):
        mats(M); count[0] += 1
        kind = 2 if name.startswith('cf') and count[0] % 3 == 0 else (count[0] % 4)
        s = max(0.55, min(1.15, specs[0]['rp'] * 0.7))
        cluster(C, M, f'{name}c{count[0]}', tuple(fr.location), s, kind, N, (0, 0, 0.0))
        return []
    def wall_stub(name, M, f0, f1, center, size, num, seed=1, facing=(R90, 0, 0), coll=None, radii=(0.35, 1.4), mats_=None):
        mats(M); rnd = random.Random(seed)
        for i in range(max(8, num // 3)):
            loc = tuple(center[k] + rnd.uniform(-0.5, 0.5) * size[k] for k in range(3))
            if loc[1] > 28.5: continue
            cluster(coll, M, f'{name}{i}', loc, rnd.uniform(0.6, 1.1), rnd.choice([0, 1, 2, 2, 3]), f1,
                    (0, rnd.uniform(-0.4, 0.4), rnd.uniform(-0.3, 0.3) + (R90 if abs(center[0]) > 2 else 0)))
    a, b, c = G.gear_chain, K.gear_wall, K.arbor
    G.gear_chain, K.gear_wall = chain_stub, wall_stub
    try:
        G.shot_1E()
    finally:
        G.gear_chain, K.gear_wall = a, b

SHOTS = {'1A': shot_1A, '1B': shot_1B, '1C': shot_1C, '1D': shot_1D, '1E': shot_1E}
if __name__ == '__main__':
    sid = str(arg('--shot', '1A'))
    SHOTS[sid]()
    finish(sid)
