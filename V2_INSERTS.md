# v2 – corner inserts (superseded)

The earlier design, kept for reference. It needs the original aluminium feet fitted; see the
[README](README.md) for the current full-width bars. The renders it referred to were lost with the old
disk.

3D-printed inserts that put the **Lian Li V3000 PLUS** case on swivel castors, without drilling or
cutting anything.

The case's own aluminium feet stay on, held by their original screws. A printed insert slides into each
foot's channel, the way the stock plastic insert does in the rear feet, and carries a standard 2" plate
castor. The case weight passes through the aluminium foot into the insert, so the plastic is loaded almost
entirely in compression.


## Parts this was designed for

| | |
|---|---|
| Case | [Lian Li V3000 PLUS](https://lian-li.com/product/v3000-plus/). Lian Li publishes a [STEP model](https://lian-li.com/downloads/20230207_V3000%20PLUS_3D.7z), which this design was measured from. |
| Castors | [ASHGOOB 2" caster wheels, set of 4, PU, with brake (Amazon B085RQFMYR)](https://www.amazon.com/dp/B085RQFMYR) |
| Castor plate (measured) | 70 × 50 × 1.8 mm, flat top. Four 12 × 8 mm slots on a ~50 × 35 mm pattern. |
| Printer / material | Bambu Lab P1S, PETG for the final parts, PLA for fit tests |

Another 2" plate castor should work if its plate is about 70 × 50 mm with a hole pattern close to 50 × 35 mm. The castor's slots allow about ±2 mm of play. Other sizes are a parameter change; see [Customising](#customising).

## How it works


- **Square section:** the insert fills the aluminium channel like Lian Li's own plastic insert, and its square section sits over the channel's bottom lip. Two **M3 countersunk screws**, through the existing countersunk holes in the top of the foot, pull it up tight against the aluminium.
- **Case screws:** the original screws go through counterbores in the insert. They leave 2 mm of plastic under each head, like the stock insert, so they clamp the insert as well as the foot.
- **Castor mounting:**
  - The castor bolts on with **M5×10 bolts into captive M5 nuts**.
  - The two outer bolts pass up through the channel's open bottom slot, so the aluminium needs no drilling.
  - The castor sits about 15 mm inward of the case edge, centered 60 mm from the end of the foot.
- **Inward extension:** the part that carries the inner half of the castor stays 11 mm below the bottom panel. That clears the slide-out bottom dust filter, which hangs 9.5 mm below the panel, and still stops the filter from dropping out, which is the job the stock rear inserts were doing.
- **Castor height:** the castor's top plate sits 25 mm below the bottom panel, below every other part of the case, so the castor can swivel freely.



## Files

| File | What it is |
|---|---|
| `stl/castor_insert_left_front.stl`<br>`stl/castor_insert_right_front.stl`<br>`stl/castor_insert_left_rear.stl`<br>`stl/castor_insert_right_rear.stl` | The four inserts. Each corner is a different part; left and right are mirror images, and the front and rear screw layouts differ. Left and right are as seen **facing the front of the case**. Each part has its corner engraved on its inner end face. |
| `stl/nut_plugs.stl` | 10 × M5 plugs (15.0 mm), which is 8 plus 2 spares. They hold the covered M5 nuts in place while you assemble. |
| `step/*.step` | The same parts as STEP, for editing in any CAD program. |
| `adaptor_build.py` | Parametric FreeCAD script that generates all the STL and STEP files. |
| `tools/` | Scripts used to design and check the part against Lian Li's case model (see [Design tools](#design-tools)). |

## What you need (per corner)

- **The original foot and its 3 screws.**
  - The screws are about 3 mm diameter, but **not** standard M3 pitch.
  - Rear feet use the holes 20, 60 and 105.5 mm from the foot's outer end.
  - Front feet use 20, 50 and 60.
  - One front screw per foot is shorter, 6 mm instead of 8.6 mm, and goes in the forward-most hole. See the [assembly](#assembly) notes.
- **2 × M3×10 countersunk screws** (90° flat head, ISO 10642 / DIN 7991) and **2 × M3 nuts**.
  - The heads must sit flush in the foot's countersinks, because the case panel rests on them.
  - Never use pan or socket heads.
- **4 × M5×10 bolts, 4 × M5 washers, 4 × M5 nuts** and **2 × M5 plugs**.
- **1 castor.**

## Printing (Bambu Lab P1S, Bambu Studio)

- **Orientation:** the STLs are already oriented **castor face down**. Don't rotate them.
- **Layout:** all four inserts fit on one plate in a 2 × 2 layout, about 68 × 114 mm each. The plugs are already laid on a flat face; print them as they come.
- **Supports: on, "on build plate only".** Only the ledge that sits over the aluminium lip needs support. It is 14 mm wide and 5.8 mm above the bed.
  - Type: tree(auto) or normal(auto), threshold 30°.
  - Top Z distance: 0.2 mm, with 2 top interface layers.
  - In the preview, support should appear only along that ledge, and not inside any counterbore or bolt hole.
- **Skins over the M3 wells:** the two M3 nut wells on that ledge are capped with a 0.4 mm skin so supports can't grow inside them. **Poke the skin out** after printing.

| Setting | Final (PETG) | Fit test (PLA) |
|---|---|---|
| Filament profile | Bambu PETG HF / Generic PETG | Bambu PLA Basic / Generic PLA |
| Build plate | Textured PEI (or smooth PEI + glue stick) | Textured or smooth PEI |
| Layer height | 0.20 mm | 0.20–0.28 mm |
| Wall loops | 4 | 2–3 |
| Top / bottom shells | 5 / 5 | 3 / 3 |
| Sparse infill | 40 % gyroid (25 % is fine if saving filament) | 15 % |
| Supports | On, build plate only | On, build plate only |
| Plugs | 100 % infill, no supports | same |

**Use PETG for the parts that carry the case.**

The stresses are low. Each castor carries about 135 N with a 120 lb loaded case, which puts about 0.7 MPa of bending in the extension, against a material strength of about 45 MPa. PLA would probably hold, but PETG is better for this job:

- **Impact:** PETG is much tougher than PLA, which can crack if a castor drops off a step.
- **Heat:** PETG keeps its strength up to 70–75 °C; PLA starts to soften from about 50–55 °C.
- **Creep:** PETG creeps less than PLA under a permanent load.

Dry the PETG first if it has been sitting out, because wet PETG strings inside the hex wells.

## Assembly


Lay the case on its side or back and do one corner at a time.

1. **Remove the foot** from the case. On the rear feet, take out Lian Li's green plastic insert.
2. **Fit the M3 retention nuts.**
   - Push an M3 nut up into each of the two M3 wells, through the underside of the ledge.
   - Keep it pushed up at the top of the well until the screw catches it in step 5. If it drops onto the lip, the M3×10 screw can't reach it.
3. **Fit the covered M5 nuts.**
   - Drop an M5 nut into each of the two M5 wells on top of the channel section.
   - Drop an **M5 plug** in on top. It should sit flush with the top face, and it stops the nut shifting while you work.
4. **Slide the insert into the foot.** Hold the foot the right way up, top plate up, and slide the insert in from the open inner side. The foot's lip now covers the M3 wells.
5. **Fit the retention screws.** Put the two M3×10 countersunk screws down through the countersunk holes in the top of the foot and into the captive nuts. Tighten until the insert is pulled firmly against the aluminium; the heads must end up flush.
6. **Fit the remaining M5 nuts.** Drop M5 nuts into the two open wells on the inward extension.
7. **Screw the foot back onto the case** with its original screws, through the counterbores in the insert.
   - On the **front** feet, the **short 6 mm screw goes in the forward-most hole**. That hole has no plastic seat, so the short screw still reaches the case.
8. **Bolt on the castor** with M5×10 bolts and washers.
   - Tighten until snug, then about ¼ turn more.
   - Over-tightening crushes the 2.8 mm of plastic under the nuts.
   - The castor's long side runs along the foot.

## Status and things to check

- **Tested so far:** a PLA fit test of an earlier revision confirmed that every hole lines up with the real feet. The current revision changed four things and hasn't been printed yet:
  - the square section;
  - captive M3 retention nuts;
  - a 2 mm screw seat at the front;
  - the nut plugs.
- **Assumed: rubber strip thickness.** The bottom of each foot has rubber strips, assumed here to be 2.0 mm thick. The insert's castor face sits 0.5 mm below the rubber, so the castor rests on plastic, not rubber. If your strips differ, change `RUBBER_T`.
- **Assumed: short front screw position.** I'm assuming the short front screw belongs in the forward-most hole, because in the case model that hole threads into the front frame rather than the bottom panel. If yours goes elsewhere, change `SEAT["front"]` and rebuild.
- **Height:** expect the case to sit about 25 mm plus the castor's overall height above the floor.

## Customising

Every dimension is a named parameter at the top of [`adaptor_build.py`](adaptor_build.py), including:
- castor plate size and bolt pattern;
- nut sizes and fit clearances;
- rubber strip thickness;
- the screw seat per hole.

Rebuild with FreeCAD 1.x:

```sh
FreeCADCmd adaptor_build.py
# Flatpak FreeCAD:
flatpak run --command=FreeCADCmd org.freecad.FreeCAD adaptor_build.py
```

This rewrites `stl/` and `step/`.

## Design tools

The scripts in `tools/` check the design against Lian Li's own case model. They need the case STEP in `case/`; see [case/README.md](case/README.md). It isn't included because it's Lian Li's file and about 69 MB.

```sh
FreeCADCmd tools/import_case.py      # import the STEP once -> build/case.FCStd (~40 s)
FreeCADCmd tools/check_fit.py        # place all four v2 inserts and check for collisions
FreeCADCmd tools/clearance_map.py    # map how far everything hangs below the bottom panel
blender -b --factory-startup --python tools/render_blender.py -- '<json>'   # renders in images/
```

- **`check_fit.py`** places each insert at its corner and checks it against every part of the case, including the aluminium foot it sits in, and against a castor plate. It reports any overlap.
- **`clearance_map.py`** produces the map below, seen from under the case with the front at the top:
  - white means flush with the bottom panel;
  - blue to red means 0 to 25 mm below it;
  - the foot footprints are outlined in black.

  The map is what set the insert's 11 mm limit and how far down the castor sits.


Design and analysis were done with FreeCAD (Python), Blender and OpenSCAD.
