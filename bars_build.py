# Lian Li V3000 Plus castor adaptor v3 - full-width front and rear bars (aluminium feet removed).
# Run: FreeCADCmd bars_build.py   (Flatpak: flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$PWD/bars_build.py")
# Writes stl/ and step/ next to this script.
#
# Each bar screws flush to the case bottom panel through the original foot screw holes (3 per corner) and
# carries a castor right at each corner, so the case weight goes panel -> bar -> castor in compression.
# A bar is 279 mm long (wider than a P1S bed), so it prints as a left and a right half joined by a bolted
# half-lap in the middle; assemble the halves on the floor, then lift the bar up to the panel.
#
# Bar-local coords: x = case X (left = -X, as seen facing the front of the case), y = distance inward from the
# case's front (front bar) or back (rear bar) edge, w = depth below the bottom panel. Print coords: X = x,
# Y = y, Z = WB - w (castor face on the bed).
import FreeCAD as App, Part, MeshPart, math, os
V = App.Vector
ROOT = os.path.dirname(os.path.abspath(__file__))
STL_DIR, STEP_DIR = os.path.join(ROOT, "stl") + "/", os.path.join(ROOT, "step") + "/"
for d in (STL_DIR, STEP_DIR): os.makedirs(d, exist_ok=True)
FONT = next((f for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                         "/run/host/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",   # FreeCAD flatpak
                         "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
                         "C:/Windows/Fonts/arialbd.ttf", "/Library/Fonts/Arial Bold.ttf"] if os.path.exists(f)), None)
assert FONT, "no font found for label engraving - set FONT"

# ---- case (from Lian Li's STEP; see tools/) ----
EDGE = 139.5                 # case side edge at x = +-EDGE (old foot outer face)
WB = 25.0                    # castor face depth below the panel (same ride height as v2)
Y0 = 0.5                     # bar starts 0.5 mm inside the case edge (front corner blocks hang 22.5 mm at y < 0)
DEPTH = 80.0                 # bar size front-to-back
# rear: the bar sits flush on the panel across its full width. The loose bottom dust filter (hangs 9.5 mm over
# |x| <= 101, from y = 11 inward) has to be slid forward out of the bar's way or removed.
REAR_POCKETS = [(-95.5, -86.5, 18.5, 27.5, 3.8)]   # XT-001: 6 x 6 mm stud, 3.0 mm deep, x -94..-88, y 20..26
REAR_EXT_X, REAR_EXT_Y = 104.0, 118.0      # rear corners run back to the old foot's third screw
# front: logo/LED block hangs 10.2 mm over |x| <= 25.4, y <= 12.2; RGB plug 0.9 mm deep at x 73.5..102.5, y 6.6..7.8.
# The RGB pocket is closed on all sides, so it bridges cleanly when the right half prints flipped.
FRONT_POCKETS = [(-27.0, 27.0, 0.0, 13.5, 11.0), (71.0, 105.0, 4.0, 10.5, 1.5)]

# ---- original foot screws (into the panel; v2 test print confirmed these positions) ----
CASE_HOLES_V = 22.5          # in from the side edge
CASE_HOLES_Y = {"front": [20.0, 50.0, 60.0], "rear": [20.0, 60.0, 105.5]}
CASE_HOLE_D, CASE_CB_D = 4.2, 8.0
SEAT = 3.0                   # plastic under each screw head = the aluminium foot plate it replaces,
                             #   so the original screws engage the panel exactly as before

# ---- castor (ASHGOOB 2": plate 70 x 50 x 1.8, slots 12 x 8 on a 50 x 35 pattern) ----
# The plate's long side runs across the case and sticks out OUT past the side, for a wider stance. (Long side
# front-to-back would put the inner bolts on top of the case screws at y 50/60.)
PLATE_V, PLATE_Y = 70.0, 50.0
OUT = 20.0                   # castor plate edge this far outside the case side
BAR_OUT = OUT + 3.0          # bar end, so the plate stays inside the rounded corners
CORNER_R = 10.0              # plan-view corner radius
PLATE_INSET = 3.0            # plate this far in from the bar's front/back edge, same reason
CAST_V = PLATE_V / 2 - OUT   # pivot 15 mm in from the side
CAST_Y = Y0 + PLATE_INSET + PLATE_Y / 2
CAST_DV, CAST_DY = 50.0, 35.0
BOLT_D = 5.5
# M5 nut 8.0 AF x 4.0. +0.4 was too tight on earlier prints (printed holes come out small), so:
NUT_AF = 8.0 + 0.8           # well across flats - nut drops in by hand, still can't spin
NUT_T = 4.0 + 0.6            # drop-in lap pockets: depth below the top
NUT_FLOOR = 2.8              # M5x10 + washer through the 1.8 mm plate fully engages the nut
# Castor nuts drop into wells from the bar's top before it goes up; a plug on each nut fills the well to the
# top, and the panel then holds plug and nut down while the castor bolt is threaded in from below.
PLUG_FIT = 0.8               # plug is this much smaller across flats than the well (v2 plugs were too tight)
PLUG_CLR = 1.7               # plug top sits this far below the bar top (one inner well opens in the 1.5 mm RGB pocket)
PLUG_CHAMFER = 0.5           # lead-in on both plug ends
N_PLUGS = 18                 # 16 + 2 spares

# ---- centre joint: half-lap, left half below, right half on top, 4 x M5 ----
LAP_X = 30.0                 # lap spans x -30..30
LAP_CLR = 0.2                # end gap at each lap step
LAP_BOLTS = [(-15.0, 30.0), (15.0, 30.0), (-15.0, 65.0), (15.0, 65.0)]
LAP_BOLT = {"front": (20.0, True), "rear": (20.0, True)}    # length, washer (both bars are 25 mm thick)
CB_D = {True: 11.0, False: 9.5}                             # washer OD 10 / head ~8.5
LAP_TIP_GAP = 0.6            # bolt tip stops this far below the bar top (nut top sits 0.6 below it)

def box(x0, y0, z0, x1, y1, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def cyl(d, x, y, z0, z1): return Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))
def Z(w): return WB - w
def hexprism(x, y, z0, z1, af, rot=30):
    r = af / math.sqrt(3)
    pts = [V(x + r * math.cos(math.radians(60 * i + rot)), y + r * math.sin(math.radians(60 * i + rot)), z0) for i in range(6)]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, z1 - z0))

def outline(pos):
    """full bar (both halves) before the split: solid between the top surface and the castor face"""
    xo = EDGE + BAR_OUT
    body = box(-xo, Y0, 0, xo, DEPTH, Z(0))
    if pos == "rear":
        for s in (-1, 1):
            body = body.fuse(box(min(s * REAR_EXT_X, s * xo), DEPTH - 1, 0, max(s * REAR_EXT_X, s * xo), REAR_EXT_Y, Z(0)))
        body = body.removeSplitter()
    vert = [e for e in body.Edges if abs(e.BoundBox.XLength) < 1e-6 and abs(e.BoundBox.YLength) < 1e-6]
    body = body.makeFillet(CORNER_R, vert)   # round every plan-view corner
    if pos == "rear":
        for x0, x1, y0, y1, w in REAR_POCKETS:
            body = body.cut(box(x0, y0, Z(w), x1, y1, Z(0) + 1))
    else:
        for x0, x1, y0, y1, w in FRONT_POCKETS:
            body = body.cut(box(x0, y0 - 1 if y0 <= 0 else y0, Z(w), x1, y1, Z(0) + 1))
    return body.removeSplitter()

def holes(pos):
    cut = []
    for s in (-1, 1):
        x = s * (EDGE - CASE_HOLES_V)
        for y in CASE_HOLES_Y[pos]:
            cut.append(cyl(CASE_HOLE_D, x, y, -1, Z(0) + 1))
            cut.append(cyl(CASE_CB_D, x, y, -1, Z(SEAT)))
        xc = s * (EDGE - CAST_V)
        for dv in (-1, 1):
            xb = xc + dv * CAST_DV / 2
            for dy in (-1, 1):
                yb = CAST_Y + dy * CAST_DY / 2
                cut.append(cyl(BOLT_D, xb, yb, -1, NUT_FLOOR + 1))
                # flats face +-x, toward the bar ends
                cut.append(hexprism(xb, yb, NUT_FLOOR, Z(0) + 1, NUT_AF, rot=30))
    return Part.makeCompound(cut)

def split(pos, body):
    """left half keeps the lower lap, right half the upper lap; lap bolts go up from below into nuts at the top"""
    z_top, z_mid = Z(0), Z(0) / 2
    big = 400
    lower = box(-LAP_X, -big, -1, LAP_X - LAP_CLR, big, z_mid)
    upper = box(-LAP_X + LAP_CLR, -big, z_mid, LAP_X, big, big)
    if pos == "front":
        # the logo pocket leaves only a 1.5 mm skin over the lap; give it to the left half, or it hangs off the
        # front face of the flipped right half
        x0, x1, _, y1, w = FRONT_POCKETS[0]
        lower = lower.fuse(box(x0 + LAP_CLR, -big, z_mid - 1, x1 - LAP_CLR, y1, Z(w)))
        upper = upper.cut(box(x0, -big, z_mid - 1, x1, y1, big))
    left = body.common(box(-big, -big, -1, -LAP_X, big, big).fuse(lower))
    right = body.common(box(LAP_X, -big, -1, big, big, big).fuse(upper))
    tip = z_top - LAP_TIP_GAP
    bolt_len, washer = LAP_BOLT[pos]
    cb_top = tip - bolt_len + (1.0 if washer else 0.0)   # counterbore floor = washer (or head) seat
    cut = []
    for x, y in LAP_BOLTS:
        cut.append(cyl(BOLT_D, x, y, -1, z_top + 1))
        cut.append(cyl(CB_D[washer], x, y, -1, cb_top))
        cut.append(hexprism(x, y, z_top - NUT_T, z_top + 1, NUT_AF))   # nut drops in from the top
    c = Part.makeCompound(cut)
    print(pos, "lap: z_mid %.1f  M5x%d%s  counterbore %.1f deep -> %.1f under head, nut floor %.1f -> %.1f above joint" % (
        z_mid, bolt_len, " + washer" if washer else "", cb_top, z_mid - cb_top, z_top - NUT_T, z_top - NUT_T - z_mid))
    return left.cut(c).removeSplitter(), right.cut(c).removeSplitter()

def engrave(shape, text, x, y, z_top):
    ws = Part.makeWireString(text, FONT, 6.0)
    t = Part.makeCompound([Part.Face(ch, "Part::FaceMakerBullseye") for ch in ws if ch]).extrude(V(0, 0, 1.2))
    bb = t.BoundBox
    t.translate(V(x - (bb.XMin + bb.XMax) / 2, y - (bb.YMin + bb.YMax) / 2, z_top - 0.6))
    r = shape.cut(t)
    return r.Solids[0] if len(r.Solids) == 1 else r

if True:   # FreeCADCmd does not set __name__ to "__main__"
    print("WB", WB, "castor pivot %.1f in from side, %.1f in from front/back edge" % (CAST_V, CAST_Y))
    for pos in ("front", "rear"):
        body = outline(pos).cut(holes(pos)).removeSplitter()
        left, right = split(pos, body)
        lbl_y = DEPTH - 6 if pos == "front" else 90.0   # clear of the castor nut wells
        for side, s, sh in (("left", -1, left), ("right", 1, right)):
            lx = s * (EDGE - 60) if pos == "front" else s * (EDGE + REAR_EXT_X) / 2
            label = f"{pos[0].upper()}{side[0].upper()}" if pos == "rear" else f"{pos.upper()} {side.upper()}"
            sh = engrave(sh, label, lx, lbl_y, Z(0))
            sh.translate(V(-sh.BoundBox.XMin, 0, 0))
            name = f"bar_{pos}_{side}"
            bb = sh.BoundBox
            print(name, "valid", sh.isValid(), "solids", len(sh.Solids), "vol cm3", round(sh.Volume / 1000, 1),
                  "size %.1f x %.1f x %.1f" % (bb.XLength, bb.YLength, bb.ZLength))
            sh.exportStep(STEP_DIR + name + ".step")
            MeshPart.meshFromShape(Shape=sh, LinearDeflection=0.02, AngularDeflection=0.1).write(STL_DIR + name + ".stl")
    # castor nut plugs: hex prisms laid on a flat (prints cleanly), bolt clearance through, chamfered ends
    h = Z(0) - NUT_FLOOR - 4.0 - PLUG_CLR
    out = []
    for i in range(N_PLUGS):
        p = hexprism(0, 0, 0, h, NUT_AF - PLUG_FIT, rot=30)
        p = p.makeChamfer(PLUG_CHAMFER, [e for e in p.Edges if abs(e.BoundBox.ZMax - e.BoundBox.ZMin) < 1e-6])
        p = p.cut(cyl(BOLT_D + 0.1, 0, 0, -1, h + 1))
        p.rotate(V(0, 0, 0), V(0, 1, 0), 90)      # axis along X; flats (rot=30) now face +-Z, so it rests on one
        bb = p.BoundBox
        p.translate(V(-bb.XMin + (h + 4) * (i % 3), -bb.YMin + 13 * (i // 3), -bb.ZMin))
        out.append(p)
    pl = Part.makeCompound(out)
    print("castor nut plugs: %d x %.1f mm long, %.1f across flats in a %.1f well" % (N_PLUGS, h, NUT_AF - PLUG_FIT, NUT_AF))
    pl.exportStep(STEP_DIR + "castor_nut_plugs.step")
    MeshPart.meshFromShape(Shape=pl, LinearDeflection=0.02, AngularDeflection=0.1).write(STL_DIR + "castor_nut_plugs.stl")
