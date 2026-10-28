# Place each insert at its corner on the case model and check for collisions with every case part
# (including the aluminium foot it sits in) and with a 70 x 50 x 1.8 castor plate. Also writes meshes
# into build/ for tools/render_blender.py.  Run: FreeCADCmd tools/check_fit.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import FreeCAD as App, Part, Mesh, MeshPart
from common import ROOT, BUILD, CASE_DOC, ALU_FEET, REMOVED, global_shapes
sys.path.insert(0, ROOT)
doc = App.openDocument(CASE_DOC)
parts = [(l, s) for l, s in global_shapes(doc) if l not in REMOVED]
WB, EXT = 25.0, 67.25          # castor face depth, insert width (from adaptor_build.py)
M = App.Matrix
# print coords (X inward, Y along foot from outer end, Z up from castor face) -> case coords
maps = {"right_rear": (M(-1, 0, 0, 139.5, 0, 0, 1, -WB, 0, 1, 0, -313, 0, 0, 0, 1), False),
        "left_front": (M(1, 0, 0, -139.5, 0, 0, 1, -WB, 0, -1, 0, 343, 0, 0, 0, 1), False),
        "left_rear": (M(-1, 0, 0, -139.5 + EXT, 0, 0, 1, -WB, 0, 1, 0, -313, 0, 0, 0, 1), True),
        "right_front": (M(1, 0, 0, 139.5 - EXT, 0, 0, 1, -WB, 0, -1, 0, 343, 0, 0, 0, 1), True)}
ins_m, plate_m = Mesh.Mesh(), Mesh.Mesh()
ok_all = True
for k, (m, mir) in maps.items():
    s = Part.read(os.path.join(ROOT, "step", f"castor_insert_{k}.step")); s.transformShape(m)
    plate = Part.makeBox(50, 70, 1.8, App.Vector(15.25 if not mir else EXT - 65.25, 25, -1.8)); plate.transformShape(m)
    bb = s.BoundBox; bb.enlarge(1)
    hits = [(l, round(s.common(t).Volume, 3)) for l, t in parts if t.BoundBox.intersect(bb) and s.common(t).Volume > 1e-3]
    phits = [l for l, t in parts if t.BoundBox.intersect(plate.BoundBox) and plate.common(t).Volume > 1e-3]
    print(f"{k:12s} insert collisions: {hits or 'none'}   castor plate collisions: {phits or 'none'}")
    ok_all &= not hits and not phits
    ins_m.addMesh(MeshPart.meshFromShape(Shape=s, LinearDeflection=0.1)); plate_m.addMesh(MeshPart.meshFromShape(Shape=plate, LinearDeflection=0.1))
ins_m.write(os.path.join(BUILD, "m_inserts.stl")); plate_m.write(os.path.join(BUILD, "m_castorplates.stl"))
groups = {"m_panel": ["BELOW-PANEL2-T-V3000-P"], "m_alu": ALU_FEET, "m_filters": ["BOTTOM-LW-S-V3000P-K", "BELOW-LW-ZJ-V3000P"],
          "m_front": ["FRONT-MB-LR-AL-V3000P", "FRONT-MB-LR-AL-V3000P001", "TOP-SS003", "TOP-SS004", "FRONT-SHIB2-S-V3000P"],
          "m_rails": ["AL-CHE2-220_22_3", "AL-CHE2-220_22_001"]}
for name, labels in groups.items():
    mm = Mesh.Mesh()
    for l, t in parts:
        if l in labels: mm.addMesh(MeshPart.meshFromShape(Shape=t, LinearDeflection=0.2, AngularDeflection=0.4))
    mm.write(os.path.join(BUILD, name + ".stl"))
print("ALL CLEAR" if ok_all else "COLLISIONS FOUND")
