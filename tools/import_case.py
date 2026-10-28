# Import the case STEP once (~40 s) and save it as build/case.FCStd for the other tools.
# Run: FreeCADCmd tools/import_case.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import FreeCAD, Import
from common import CASE_STEP, CASE_DOC
assert os.path.exists(CASE_STEP), "download the V3000 PLUS STEP into case/ (see case/README.md)"
doc = FreeCAD.newDocument("case")
Import.insert(CASE_STEP, "case")
doc.saveAs(CASE_DOC)
print("saved", CASE_DOC, len(doc.Objects), "objects")
