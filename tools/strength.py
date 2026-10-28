# Hand calcs: forces in the v3 bars vs the strength of printed PETG. Plain Python: python3 tools/strength.py
# Units: N, mm, MPa (N/mm^2). Geometry follows bars_build.py; the castor stand-in values (trail, height) are guesses
# until measured. Every case is per castor unless it says otherwise.
import math

W = 150 * 4.44822                     # case weight, N
EDGE_TO_PIVOT = 15.0                  # pivot is 15 mm inside the case side
TRAIL = 30.0                          # pivot to wheel contact, horizontal
CASTOR_H = 65.8                       # floor to castor plate top
T, B_FRONT = 25.0, 79.5               # bar thickness, front bar depth (rear is deeper, so front governs)
SPAN = 2 * (139.5 - EDGE_TO_PIVOT)    # castor pivot to castor pivot across the bar
NUT_PERIM = 6 * 8.0 / math.sqrt(3)    # M5 nut hex perimeter (8.0 AF)
NUT_FLOOR, LAP_NUT_FLOOR, LAP_HEAD_SEAT, CASE_SEAT = 2.8, 7.9, 7.1, 3.0
CASE_HEAD_D = 5.5                     # original foot screw head (approx)

# Printed PETG, 5 walls / 40 % gyroid / 5 shells, loaded in the layer plane (all the stresses below are, apart
# from where noted). Solid PETG ~ 45-50 MPa tensile; printed parts lose some to the infill, so use 20 MPa for
# bending and 12 MPa for shear-out around nuts and screw heads. Long-term (creep) limit: keep static < ~5 MPa.
BEND_OK, SHEAR_OK, CREEP_OK = 20.0, 12.0, 5.0

CASES = {   # vertical load on one castor
    "standing still (W/4)": W / 4,
    "about to tip (all weight on 2 castors)": W / 2,
    "3 g bump on a castor already carrying W/2": 3 * W / 2,
}

def line(name, load, cap, unit="N"):
    print(f"    {name:58s} {load:7.0f} {unit} vs {cap:7.0f} {unit}  -> safety factor {cap / load:5.1f}")

print(f"case {W:.0f} N (150 lb); per castor: " + ", ".join(f"{k} {v:.0f} N" for k, v in CASES.items()))

print("\n1. Overhang past the case side (wheel trailing OUTWARD puts the load line 15 mm outside the panel edge)")
S = B_FRONT * T ** 2 / 6
for k, F in CASES.items():
    M = F * (TRAIL - EDGE_TO_PIVOT)
    print(f"  {k}: bending at the panel edge {M / S:.1f} MPa (allow {BEND_OK:g})")

print("\n2. Case screws pried in tension (same outward-trailing wheel: the bar levers about the panel edge)")
for k, F in CASES.items():
    Tsum = F * (TRAIL - EDGE_TO_PIVOT) / 22.5     # screws sit 22.5 mm inside the edge
    head_pull = math.pi * CASE_HEAD_D * CASE_SEAT * SHEAR_OK
    print(f"  {k}: {Tsum / 3:.0f} N per screw (3 per corner); screw head pulling through the 3 mm seat ~{head_pull:.0f} N")

print("\n3. Bar as a beam between its two castors (pessimistic: the panel presses evenly along the whole bar)")
S_lap = 2 * B_FRONT * (T / 2) ** 2 / 6            # centre joint: two 12.5 mm halves, not counted as one piece
for k, F in CASES.items():
    M = 2 * F * SPAN / 8                           # bar load = 2 castors' worth, uniform
    sig = M / S_lap
    lap_bolt = M / 30 / 2                          # bolt rows 30 mm apart, 2 bolts per row
    print(f"  {k}: centre joint bending {sig:4.1f} MPa (allow {BEND_OK:g}, creep {CREEP_OK:g}); lap bolt {lap_bolt:.0f} N")
print(f"  lap nut pulling through its {LAP_NUT_FLOOR} mm floor ~{NUT_PERIM * LAP_NUT_FLOOR * SHEAR_OK:.0f} N; "
      f"bolt head through its {LAP_HEAD_SEAT} mm seat ~{math.pi * 10 * LAP_HEAD_SEAT * SHEAR_OK:.0f} N")

print("\n4. Wheel snagging (cable, threshold) - horizontal force H at the floor, levered up into the bar")
nut_cap = NUT_PERIM * NUT_FLOOR * SHEAR_OK
for d, lever in (("front/back", 25 + 17.5), ("sideways", 35 + 25)):
    per_H = CASTOR_H / (2 * lever)                 # tension per bolt (2 bolts on the far row) per N of H
    print(f"  {d:10s}: each far bolt pulls its nut down {per_H:.2f} x H; nut through its {NUT_FLOOR} mm floor "
          f"~{nut_cap:.0f} N -> plastic holds to H ~{nut_cap / per_H:.0f} N per castor")
print(f"  for scale: pushing the whole case over sideways takes ~{0.27 * W:.0f} N total at the centre of gravity")

print("\n5. Bearing under the castor plate (40 mm swivel race on the bar's castor face)")
for k, F in CASES.items():
    print(f"  {k}: {F / (math.pi * 20 ** 2):.2f} MPa")
