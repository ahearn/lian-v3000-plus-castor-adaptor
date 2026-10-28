import sys; sys.path.insert(0, "/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor/tools")
import FreeCAD as App, Part
from common import CASE_DOC, ALU_FEET, REMOVED, global_shapes
R = "/home/ahearn/code/Lian3000CastorAdaptor/lian-v3000-plus-castor-adaptor/step/"
WB = 25.0
parts = []
for pos in ("front", "rear"):
    for side, x0 in (("left", -139.5), ("right", -29.8)):
        s = Part.read(R + f"bar_{pos}_{side}.step"); s.translate(App.Vector(x0, 0, 0))
        m = App.Matrix()   # (x, y, z) -> case (X, Y, Z)
        if pos == "front": m.A = [1,0,0,0, 0,0,1,-WB, 0,-1,0,343, 0,0,0,1]
        else:              m.A = [1,0,0,0, 0,0,1,-WB, 0,1,0,-313, 0,0,0,1]
        s = s.transformGeometry(m); parts.append((f"{pos}_{side}", s))
        print(f"{pos}_{side} case bbox", s.BoundBox)
doc = App.openDocument(CASE_DOC)
hits = 0
for label, c in global_shapes(doc):
    if label in ALU_FEET + REMOVED or c.BoundBox.YMin > -0.01: continue
    if label == "BOTTOM-LW-S-V3000P-K":   # loose dust filter: report only
        for n, s in parts:
            if c.BoundBox.intersect(s.BoundBox) and s.common(c).Volume > 0.01: print("FILTER overlaps", n)
        continue
    for n, s in parts:
        if not c.BoundBox.intersect(s.BoundBox): continue
        v = s.common(c).Volume
        if v > 0.01: print("HIT", n, label, round(v, 2), "mm3"); hits += 1
# halves vs each other
for i in range(len(parts)):
    for j in range(i + 1, len(parts)):
        v = parts[i][1].common(parts[j][1]).Volume
        if v > 0.01: print("OVERLAP", parts[i][0], parts[j][0], round(v, 2))
print("hits", hits)
