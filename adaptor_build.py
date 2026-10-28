# Lian Li V3000 Plus castor adaptor v2 - printed insert for the original aluminium foot channel.
# Run: FreeCADCmd adaptor_build.py   (Flatpak: flatpak run --command=FreeCADCmd org.freecad.FreeCAD adaptor_build.py)
# Writes stl/ and step/ next to this script.
#
# Foot-local coords: v = inward from case side edge, u = along foot from its outer (front/back) end,
# w = depth below the case bottom panel. The aluminium foot stays on the case with its original screws;
# this insert fills the channel, pokes down through the channel's open bottom slot and extends inward
# to carry the castor. Print coords: X = v, Y = u, Z = WB - w (castor face on the bed).
import FreeCAD as App, Part, MeshPart, math, os
V = App.Vector
ROOT = os.path.dirname(os.path.abspath(__file__))
STL_DIR, STEP_DIR = os.path.join(ROOT, "stl") + "/", os.path.join(ROOT, "step") + "/"
for d in (STL_DIR, STEP_DIR): os.makedirs(d, exist_ok=True)
# any bold sans TTF works for the engraved labels; first one found wins
FONT = next((f for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                         "/run/host/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",   # FreeCAD flatpak
                         "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
                         "C:/Windows/Fonts/arialbd.ttf", "/Library/Fonts/Arial Bold.ttf"] if os.path.exists(f)), None)
assert FONT, "no font found for label engraving - set FONT"

# ---- aluminium foot channel (FOOT-V3000-P) ----
TOP_T = 3.0          # top plate thickness (w 0..3)
WALL_T = 3.0         # outer wall (v 0..3)
LIP_TOP, LIP_BOT, LIP_EDGE = 19.5, 22.5, 17.0   # bottom lip w 19.5..22.5, spans v 0..17
CHAN_W = 28.5        # top plate / open inner edge at v = 28.5
CHAN_LEN = 114.0     # inner end is cut on a slant; lip ends ~115
RUBBER_T = 2.0       # rubber strip under the lip (ASSUMED - measure)
CLR = 0.2            # fit clearance to the aluminium
WB = LIP_BOT + RUBBER_T + 0.5   # insert bottom / castor face depth below panel

# ---- case screws (original, through the foot top plate) ----
CASE_HOLES_V = 22.5
CASE_HOLES_U = [20, 50, 60, 105.5]   # rear uses 20/60/105.5, front 20/50/60
CASE_HOLE_D, CASE_CB_D = 4.2, 8.0     # oversize: measured hole is ~0.45 off the CAD position
# plastic under each screw head (like the green insert's 2 mm seat), keyed by hole position u.
# Front u=20 (forward-most) is 0: that hole threads into the front frame, not the bottom panel, and is
# assumed to take the short 6 mm screw, whose head therefore sits on the aluminium as originally.
SEAT = {"rear": {20: 2.0, 50: 2.0, 60: 2.0, 105.5: 2.0},
        "front": {20: 0.0, 50: 2.0, 60: 2.0, 105.5: 2.0}}
# retention screws: M3x10 countersunk down through the foot top's countersunk holes into captive M3 nuts.
# The nut well opens downward onto the lip (which covers it). The nut is pushed up to the well ceiling before
# the insert goes in; tightening pulls it against the ceiling and clamps the insert to the aluminium top plate.
RET_U, RET_V = [15, 100], 11.3
RET_HOLE_D = 3.4
M3_AF, M3_T = 5.5 + 0.3, 2.4
RET_CEIL = 6.6                        # nut spans w 6.6..9.0; M3x10 tip at w~10
MEMBRANE = 0.4                        # sacrificial skin over well mouths so supports can't grow inside; poke out
LIP_CLR = 0.3                         # clearance over the lip (support-side surface is rougher)
PLUG_CLR = 0.2                        # plugs are this much shorter than the gap they fill
PLUG_FIT_M5 = 0.8                     # plug is this much smaller across flats than its well (laid-down
                                      #   plugs print slightly fat, wells slightly small)
PLUG_CHAMFER = 0.5                    # lead-in on both plug ends

# ---- castor (ASHGOOB 2": plate 70 x 50 x 1.8, slots 12 x 8, flat top) ----
BOLT_V_OUT = (LIP_EDGE + CHAN_W) / 2  # outer bolts go up through the channel's open bottom slot
CAST_DV, CAST_DU = 35.0, 50.0         # slot-centre pattern (across, along)
CAST_U = 60.0                         # clears case screws at 20/50/60/105.5 by >= 15
CAST_V = BOLT_V_OUT + CAST_DV / 2
PLATE_V, PLATE_U = 50.0, 70.0
BOLT_D = 5.5
NUT_AF, NUT_T = 8.0 + 0.4, 4.0 + 0.4
NUT_FLOOR = 2.8                       # plastic between nut and castor plate; M5x10 + washer fully engages

# ---- inward extension (under the case, below the rear dust filter which hangs 9.5) ----
EXT_TOP = 11.0
EXT_V1 = CAST_V + PLATE_V / 2 + 2.0
EXT_U0, EXT_U1 = CAST_U - PLATE_U / 2 - 3.0, CAST_U + PLATE_U / 2 + 3.0

def Z(w): return WB - w
def box(x0, y0, z0, x1, y1, z1): return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
def cyl(d, x, y, z0, z1): return Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))
def hexwell(x, y, z0, z1, af=NUT_AF):
    r = af / math.sqrt(3)
    pts = [V(x + r * math.cos(math.radians(60 * i + 30)), y + r * math.sin(math.radians(60 * i + 30)), z0) for i in range(6)]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, z1 - z0))

def build(seat):
    v0, v_lip, top = WALL_T + CLR, LIP_EDGE + CLR, TOP_T
    w_lip = LIP_TOP - LIP_CLR
    # channel profile in (v, w): fills the channel like the original green insert (needs support under the ledge)
    prof = [(v0, top), (CHAN_W, top), (CHAN_W, WB), (v_lip, WB), (v_lip, w_lip), (v0, w_lip)]
    face = Part.Face(Part.makePolygon([V(v, 0, Z(w)) for v, w in prof] + [V(prof[0][0], 0, Z(prof[0][1]))]))
    body = face.extrude(V(0, CHAN_LEN, 0))
    body = body.fuse(box(CHAN_W - 0.01, EXT_U0, 0, EXT_V1, EXT_U1, Z(EXT_TOP))).removeSplitter()
    cut = []
    for u in CASE_HOLES_U:
        cut.append(cyl(CASE_HOLE_D, CASE_HOLES_V, u, -1, Z(0) + 1))
        cut.append(cyl(CASE_CB_D, CASE_HOLES_V, u, -1, Z(top + seat[u]) if seat[u] > 0 else Z(0) + 1))
    for u in RET_U:
        cut.append(cyl(RET_HOLE_D, RET_V, u, Z(w_lip) + MEMBRANE, Z(0) + 1))
        cut.append(hexwell(RET_V, u, Z(w_lip) + MEMBRANE, Z(RET_CEIL), M3_AF))
    for v in (CAST_V - CAST_DV / 2, CAST_V + CAST_DV / 2):
        for u in (CAST_U - CAST_DU / 2, CAST_U + CAST_DU / 2):
            cut.append(cyl(BOLT_D, v, u, -1, Z(0) + 1))
            cut.append(hexwell(v, u, NUT_FLOOR, Z(0) + 1))   # nut drops in from the top before assembly
    return body.cut(Part.makeCompound(cut)).removeSplitter()

def engrave(shape, text, face_x, readdir):
    ws = Part.makeWireString(text, FONT, 5.0)
    t = Part.makeCompound([Part.Face(ch, "Part::FaceMakerBullseye") for ch in ws if ch]).extrude(V(0, 0, 1.2))
    bb = t.BoundBox
    m = App.Matrix(); m.move(V(-bb.XMin, -bb.YMin, -0.6))
    rot = App.Matrix(0, 0, -readdir, face_x, readdir, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1)
    t = t.transformGeometry(rot.multiply(m))
    tb = t.BoundBox
    mid = (EXT_U0 + EXT_U1) / 2
    t.translate(V(0, mid - (tb.YMin + tb.YMax) / 2, 4.5 - tb.ZMin))
    r = shape.cut(t)
    return r.Solids[0] if len(r.Solids) == 1 else r

def plugs():
    # M5 plugs: fill the covered well above the nut (nut on the floor, plug up to the foot's top plate).
    w_lip = LIP_TOP - LIP_CLR
    m5_h = (Z(TOP_T) - NUT_FLOOR) - 4.0 - PLUG_CLR
    def lay_down(shape, h, x, y):
        # hex prism axis along Z -> along X, resting on a flat (vertices are at 90/270 deg, flats face +-X)
        shape.rotate(V(0, 0, 0), V(0, 1, 0), 90)
        bb = shape.BoundBox
        shape.translate(V(x - bb.XMin, y - (bb.YMin + bb.YMax) / 2, -bb.ZMin))
        return shape
    def chamfer_ends(prism, h):
        return prism.makeChamfer(PLUG_CHAMFER, [e for e in prism.Edges
                                                if abs(e.BoundBox.ZMax - e.BoundBox.ZMin) < 1e-6])
    out = []
    for i in range(10):   # 8 + 2 spares
        p = chamfer_ends(hexwell(0, 0, 0, m5_h, NUT_AF - PLUG_FIT_M5), m5_h).cut(cyl(BOLT_D + 0.1, 0, 0, -1, m5_h + 1))
        out.append(lay_down(p, m5_h, 20 * (i % 2), 11 * (i // 2)))
    print("M5 plug height %.2f" % m5_h)
    return Part.makeCompound(out)

corners = {  # name: (seat, mirrored?)
    "right_rear": ("rear", False), "left_front": ("front", False),
    "left_rear": ("rear", True), "right_front": ("front", True)}
if True:   # FreeCADCmd does not set __name__ to "__main__"
    print("WB", WB, "castor centre v,u", CAST_V, CAST_U, "ext", EXT_V1, EXT_U0, EXT_U1)
    for name, (pos, mir) in corners.items():
        s = build(SEAT[pos])
        label = name.replace("_", " ").upper()
        if mir:
            s = s.mirror(V(0, 0, 0), V(1, 0, 0)); s.translate(V(EXT_V1, 0, 0))   # inner face now X=0
            s = engrave(s, label, 0.0, -1)
        else:
            s = engrave(s, label, EXT_V1, 1)
        print(name, "valid", s.isValid(), "solids", len(s.Solids), "vol cm3", round(s.Volume / 1000, 1), "bb", s.BoundBox)
        s.exportStep(STEP_DIR + f"castor_insert_{name}.step")
        MeshPart.meshFromShape(Shape=s, LinearDeflection=0.02, AngularDeflection=0.1).write(STL_DIR + f"castor_insert_{name}.stl")
    pl = plugs()
    pl.exportStep(STEP_DIR + "nut_plugs.step")
    MeshPart.meshFromShape(Shape=pl, LinearDeflection=0.02, AngularDeflection=0.1).write(STL_DIR + "nut_plugs.stl")
