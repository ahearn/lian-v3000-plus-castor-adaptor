# Export v3 bars (fitted and exploded), simple castors and the case as meshes in case coords for Blender.
import sys; sys.path.insert(0, "/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor/tools")
import FreeCAD as App, Part, Mesh, MeshPart, math
from common import CASE_DOC, BUILD, ALU_FEET, REMOVED, global_shapes
R = "/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor/step/"
WB = 25.0; V = App.Vector
def tomesh(shapes, defl=0.1):
    m = Mesh.Mesh()
    for s in shapes: m.addMesh(MeshPart.meshFromShape(Shape=s, LinearDeflection=defl, AngularDeflection=0.3))
    return m
def place(s, pos, dx=0, dy=0, dz=0):
    s = s.copy(); m0 = App.Matrix(); m0.move(V(dx, dy, dz)); s.transformShape(m0, True); m = App.Matrix()
    m.A = [1,0,0,0, 0,0,1,-WB, 0,-1,0,343, 0,0,0,1] if pos == "front" else [1,0,0,0, 0,0,1,-WB, 0,1,0,-313, 0,0,0,1]
    s.transformShape(m, True); return s
def castor(swing):
    # stand-in for the ASHGOOB 2": 70 x 50 plate (70 across x), swivel housing, yoke, 50 mm wheel trailing 30 mm.
    # swing = direction the wheel trails, degrees about the vertical (0 = +y in bar coords)
    p = Part.makeBox(70, 50, 1.8, V(-35, -25, -1.8))   # long side across the case
    p = p.fuse(Part.makeCylinder(20, 8, V(0, 0, -9.8)))
    axle_z, trail = -9.8 - 6 - 25, 30.0
    y = [Part.makeBox(26, 38, 4, V(-13, -8, -13.8))]                       # yoke top
    for sx in (-13, 10):                                                    # yoke side plates down to the axle
        y.append(Part.makeBox(3, 16, -axle_z - 9.8 + 4, V(sx, trail - 8, axle_z - 4)))
    y.append(Part.makeCylinder(25, 20, V(-10, trail, axle_z), V(1, 0, 0)))  # wheel
    y.append(Part.makeCylinder(4, 26, V(-13, trail, axle_z), V(1, 0, 0)))   # axle boss
    c = y[0]
    for k in y[1:]: c = c.fuse(k)
    r = App.Matrix(); r.rotateZ(math.radians(swing)); c.transformShape(r, True)
    return p.fuse(c)
bars = {"left": [], "right": []}; exploded = []; cast = []
for pos in ("front", "rear"):
    for side, x0 in (("left", -162.5), ("right", -29.8)):   # left XMin = -(EDGE + BAR_OUT)
        s = Part.read(R + f"bar_{pos}_{side}.step")
        bars[side].append(place(s, pos, x0))
        exploded.append(place(s, pos, x0 - (60 if side == "left" else 0), dz=-(90 if side == "left" else 45)))   # left half slides out and down  # left half lower, drops further
    for sx in (-1, 1):
        c = castor(0 if pos == "front" else 180)   # rolling forward: every wheel trails toward the back
        cast.append(place(c, pos, sx * (139.5 - 15), 0.5 + 3 + 25, 0)); print("castor", pos, sx, cast[-1].BoundBox, "solids", len(cast[-1].Solids))
tomesh(bars["left"]).write(BUILD + "/v3_left.stl"); tomesh(bars["right"]).write(BUILD + "/v3_right.stl")
tomesh(exploded).write(BUILD + "/v3_exploded.stl"); tomesh(cast, 0.3).write(BUILD + "/v3_castors.stl")
doc = App.openDocument(CASE_DOC)
case, flt = [], []
for l, s in global_shapes(doc):
    if l in ALU_FEET + REMOVED: continue
    if l == "BOTTOM-LW-S-V3000P-K":
        s = s.copy(); s.translate(V(0, 0, 72)); flt.append(s)   # loose filter slid 72 mm forward, clear of the rear bar
    else: case.append(s)
tomesh(case, 1.0).write(BUILD + "/v3_case.stl"); tomesh(flt, 0.3).write(BUILD + "/v3_filter.stl")
print("bbox case", Part.makeCompound(case).BoundBox)
