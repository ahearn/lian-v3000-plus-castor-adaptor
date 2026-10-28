# Tip-over stability of the case on its castors, with every wheel swung to its worst (inward) position.
# Plain Python, no FreeCAD: python3 tools/stability.py
#
# Case coords as in the rest of the project: X across (side edges at +-139.5), Z front-to-back (front end 343,
# rear end -313), heights measured up from the floor. Each wheel touches the floor TRAIL behind its swivel
# pivot, in the direction it trails; "inward" swings that contact point toward the middle of the case, which
# shrinks the support rectangle. The case tips about the nearest edge of that rectangle once the resultant of
# gravity and any sideways force passes outside it.
import math

W_LB = 150.0
W_N = W_LB * 4.44822
TRAIL = 30.0          # swivel pivot to wheel axle, horizontal (stand-in value; measure yours)
RIDE = 25.0 + 65.8    # bottom panel height above the floor: bar 25 + castor overall height
CASE_H = 650.6        # bottom panel to top of the case (Lian Li model)
SIDE, FRONT, REAR = 139.5, 343.0, -313.0

DESIGNS = {           # pivot: (in from side, in from front/back edge)
    "v2 inserts":            (40.0, 60.0),
    "v3, first version":     (26.5, 35.5),
    "v3, 20 mm overhang":    (15.0, 28.5),
}
COG_H = {"low (heavy parts at the bottom)": 0.35, "middle of the case": 0.50, "high": 0.60}   # fraction of CASE_H

def rect(piv_side, piv_end, mode):
    """support rectangle (x half-width, front z, rear z) with the wheels swung inward"""
    px, pzf, pzr = SIDE - piv_side, FRONT - piv_end, REAR + piv_end
    if mode == "sideways":   dx, dz = TRAIL, 0.0                   # wheels point at the case's centre line
    elif mode == "lengthways": dx, dz = 0.0, TRAIL                 # wheels point at the case's middle, front-to-back
    else:                    # each wheel points at the case centre
        cz = (pzf + pzr) / 2
        r = math.hypot(px, pzf - cz); dx, dz = TRAIL * px / r, TRAIL * (pzf - cz) / r
    return px - dx, pzf - dz, pzr + dz

def report(cog_x=0.0, cog_z=None):
    print(f"Case {W_LB:.0f} lb, wheel trail {TRAIL:.0f} mm, panel {RIDE:.0f} mm off the floor, top {RIDE + CASE_H:.0f} mm\n")
    for name, (ps, pe) in DESIGNS.items():
        print(f"== {name}: pivots {ps:g} mm in from the sides, {pe:g} mm in from the ends")
        for mode in ("sideways", "lengthways", "diagonal"):
            hx, zf, zr = rect(ps, pe, mode)
            cz = (FRONT + REAR) / 2 if cog_z is None else cog_z
            d_side = hx - abs(cog_x); d_end = min(zf - cz, cz - zr)
            print(f"  wheels turned in {mode:10s}: track {2 * hx:5.0f} mm, wheelbase {zf - zr:5.0f} mm")
            for cname, f in COG_H.items():
                h = RIDE + f * CASE_H
                a_side = math.degrees(math.atan(d_side / h)); a_end = math.degrees(math.atan(d_end / h))
                push = W_LB * d_side / (RIDE + CASE_H)         # sideways push at the top edge that starts a tip
                lift = (math.hypot(d_side, h) - h) / 1000 * W_N   # work to lift the CoG over the edge
                print(f"    CoG {cname:32s} {h:4.0f} mm up: tips sideways at {a_side:4.1f} deg "
                      f"(a = {d_side / h:.2f} g, push at top {push:4.1f} lb, {lift:4.1f} J), end-over at {a_end:4.1f} deg")
        print()

if __name__ == "__main__":
    report()
    print("CoG 20 mm toward one side (e.g. heavy GPUs on that side), middle height, new design:")
    hx, _, _ = rect(*DESIGNS["v3, 20 mm overhang"], "sideways")
    h = RIDE + 0.5 * CASE_H
    for off in (0, 10, 20, 30):
        d = hx - off
        print(f"  offset {off:2d} mm: tips toward that side at {math.degrees(math.atan(d / h)):4.1f} deg, push at top {W_LB * d / (RIDE + CASE_H):4.1f} lb")
