# Shared paths/helpers for the FreeCAD analysis tools. Case model: Lian Li's V3000 PLUS STEP, placed in case/.
# CAD frame of the case STEP: Y up, bottom panel underside at Y=0, front panel toward +Z, viewer's left = -X.
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASE_STEP = os.path.join(ROOT, "case", "V3000 PLUS_Standard.stp")
BUILD = os.path.join(ROOT, "build"); os.makedirs(BUILD, exist_ok=True)
CASE_DOC = os.path.join(BUILD, "case.FCStd")
ALU_FEET = ["FOOT-V3000-P", "FOOT-V3000-P001", "FOOT-V3000-P002", "FOOT-V3000-P003"]
# parts that go away or are duplicates in the STEP: green rear-foot inserts + a second copy of the feet
REMOVED = ["FOOT", "FOOT001", "MANIFOLD_SOLID_BREP_54", "MANIFOLD_SOLID_BREP_55",
           "FOOT-V3000-P005", "FOOT-V3000-P006", "FOOT-V3000-P007", "FOOT-V3000-P008"]

def global_shapes(doc):
    """(label, shape-in-case-coords) for every leaf solid of the imported assembly."""
    out = []
    for o in doc.Objects:
        if o.TypeId == "Part::Feature" and not o.Shape.isNull():
            s = o.Shape.copy(); s.Placement = o.getGlobalPlacement(); out.append((o.Label, s))
    return out
