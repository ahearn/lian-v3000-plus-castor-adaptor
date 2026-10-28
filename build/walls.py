src = open("/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor/bars_build.py").read()
src = src[:src.index("if True:")].replace('os.path.dirname(os.path.abspath(__file__))', '"/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor"')
exec(src)
def groups(pos):
    g = []
    for s in (-1, 1):
        x = s * (EDGE - CASE_HOLES_V)
        for y in CASE_HOLES_Y[pos]:
            g.append((f"screw {s:+d} y{y:g}", Part.makeCompound([cyl(CASE_HOLE_D, x, y, -1, Z(0) + 1), cyl(CASE_CB_D, x, y, -1, Z(SEAT))])))
        xc = s * (EDGE - CAST_V)
        for dv in (-1, 1):
            xb = xc + dv * CAST_DV / 2; outer = abs(xb) > abs(xc)
            for dy in (-1, 1):
                yb = CAST_Y + dy * CAST_DY / 2
                c = [cyl(BOLT_D, xb, yb, -1, NUT_FLOOR + 1), hexprism(xb, yb, NUT_FLOOR, Z(0) + 1, NUT_AF, rot=30)]
                g.append((f"castor nut {'out' if outer else 'in'} {s:+d} y{yb:g}", Part.makeCompound(c)))
    w_top = 0.0; z_top = Z(w_top); tip = z_top - LAP_TIP_GAP
    L, wsh = LAP_BOLT[pos]; cb = tip - L + (1.0 if wsh else 0.0)
    for x, y in LAP_BOLTS:
        g.append((f"lap bolt x{x:g} y{y:g}", Part.makeCompound([cyl(BOLT_D, x, y, -1, z_top + 1), cyl(CB_D[wsh], x, y, -1, cb), hexprism(x, y, z_top - NUT_T, z_top + 1, NUT_AF)])))
    return g
for pos in ("front", "rear"):
    body = outline(pos); faces = body.Faces; g = groups(pos)
    print(f"== {pos}")
    for i, (n, sh) in enumerate(g):
        if not n.startswith(("castor", "lap")): continue
        best = []
        for j, (m, sh2) in enumerate(g):
            if i != j: best.append((sh.distToShape(sh2)[0], m))
        for f in faces:
            d = sh.distToShape(f)[0]
            if d > 1e-3: best.append((d, "outer face"))
        best.sort(); print(f"  {n:28s} thinnest walls: " + ", ".join(f"{d:.1f} to {m}" for d, m in best[:2]))
