# Lian Li V3000 PLUS – castor bars

Two 3D-printed bars that put the **Lian Li V3000 PLUS** case on swivel castors, with no drilling or cutting.
They replace the case's aluminium feet. Each bar runs the full width of the case and screws flush to the
bottom panel through the original foot screw holes, using the original screws. There's a castor at each
corner, sticking 20 mm out past the side of the case for a wider stance. The case weight goes from the panel into the bar and then the castor, so the plastic only carries
compression.

![The case from below the front-left corner, with both bars and four castors fitted](images/v3_underside.png)

*Seen from below the front-left corner. The left halves are amber, the right halves orange, the castors
black, and the dust filter (blue) is slid forward.*

This is version 3. It replaced the v2 corner inserts, which fitted inside the aluminium feet and had two
problems:
- the case wobbled when the castors swivelled;
- the plates pinched and flexed.

The v2 files are in this repo's git history.

## Parts this was designed for

| | |
|---|---|
| Case | [Lian Li V3000 PLUS](https://lian-li.com/product/v3000-plus/), with the aluminium feet removed. Lian Li publishes a [STEP model](https://lian-li.com/downloads/20230207_V3000%20PLUS_3D.7z), which this design was measured from. |
| Castors | [ASHGOOB 2" caster wheels, set of 4, PU, with brake (Amazon B085RQFMYR)](https://www.amazon.com/dp/B085RQFMYR) |
| Castor plate (measured) | 70 × 50 × 1.8 mm, flat top. Four 12 × 8 mm slots on a ~50 × 35 mm pattern. |
| Printer / material | Bambu Lab P1S, PETG |

Any 2" plate castor should work if its plate is about 70 × 50 mm and its holes are close to a 50 × 35 mm
pattern. For other sizes, see [Customising](#customising).

## How it works

- **Two bars:** one at the front and one at the rear, each 25 mm thick. They run the full case width
  (279 mm) and stick out 23 mm past each side, so each bar is 325 mm long. All plan-view corners are rounded
  (10 mm radius).
  - Each bar is screwed flat against the bottom panel across its whole width, using the 3 original foot
    screws at each corner.
  - The front bar has pockets on top for the logo light and the RGB plug. The rear bar has a pocket for a
    small stud near the rear left.
- **Castors at the corners:**
  - Each castor plate's long side runs across the case, and the plate sticks out 20 mm past the case side.
    It sits 3 mm in from the bar's front or back edge, inside the rounded corner.
  - The swivel pivot is 15 mm in from the side and 28.5 mm in from the end. With v2 it was about
    40 mm and 60 mm in.
  - The wheels swing further out past the edge of the case when they turn.
- **Castor nuts:**
  - The castor nuts drop into hex wells from the top of the bar, and a printed plug goes in on top of
    each nut.
  - Once the bar is screwed up, the bottom panel holds the inner plugs and nuts down. The outer wells
    are outside the case, so nothing covers them: hold those plugs down with a finger while you start
    each bolt.
- **Halves:** each bar prints as a left and a right half that bolt together with a half-lap joint in the
  middle.
- **Height:** the castor plate sits 25 mm below the bottom panel, the same as v2.
- **Dust filter:** the slide-out bottom dust filter has to move about 70 mm forward, or come out, to clear
  the rear bar. After that it can't be removed with the bars fitted. Its fixed rail on the right stops 8 mm
  short of the rear bar.

| Rear corner | Front corner |
|---|---|
| ![Rear-left corner from below](images/v3_rear_corner.png) | ![Front-left corner from below](images/v3_front_corner.png) |

![Exploded view of the two halves of each bar](images/v3_exploded.png)

| Side view | From the back |
|---|---|
| ![Left side of the case on its castors](images/v3_side.png) | ![Rear view of the case on its castors](images/v3_rear_view.png) |

## Files

| File | What it is |
|---|---|
| `stl/bar_front_left.stl`<br>`stl/bar_front_right.stl`<br>`stl/bar_rear_left.stl`<br>`stl/bar_rear_right.stl` | The four bar halves. Left and right are as seen **facing the front of the case**. Each is labelled on its top face (`FRONT LEFT`, `RL`, …). The front halves are 192 × 80 × 25 mm and the rear halves 192 × 118 × 25 mm. |
| `stl/castor_nut_plugs.stl` | 18 hex plugs, 16.5 mm long: 16 to use and 2 spares. |
| `bambu/castor_bars_P1S_PETG-HF.3mf` | Bambu Studio project with all parts laid out on two plates. |
| `step/*.step` | The same parts as STEP, for editing in any CAD program. |
| `bars_build.py` | Parametric FreeCAD script that generates the bar and plug STL and STEP files. |
| `images/` | Renders of the bars on Lian Li's case model. |
| `tools/`, `build/fitcheck.py`, `build/mesh_v3.py`, `build/walls.py` | Design and checking scripts (see [Design tools](#design-tools)). |

## What you need

| Item | Qty | Where |
|---|---|---|
| Printed bar halves | 4 | one of each STL |
| Printed castor nut plugs | 16 (+2 spare) | `castor_nut_plugs.stl` |
| 2" plate castors | 4 | |
| M5×10 bolts + M5 washers | 16 + 16 | castors, 4 per corner |
| M5×20 bolts + M5 washers | 8 + 8 | centre joints, 4 per bar |
| M5 hex nuts (8 mm across flats) | 24 | 16 castor + 8 joint |
| Original foot screws | 12 | 3 per corner |
| Tape (optional) | | holds the plugs in while you lift a bar |

The original screws are about 3 mm diameter but **not** standard M3 pitch. Each front corner has one short
screw (6 mm instead of 8.6 mm), which goes in the forward-most hole.

## Printing (Bambu Lab P1S, Bambu Studio)

**Ready-made project:** open `bambu/castor_bars_P1S_PETG-HF.3mf` in Bambu Studio. It's set up for a P1S
(0.4 nozzle, textured PEI plate) with Bambu PETG HF and the settings below, already on two plates:
- **Plate 1:** both rear halves, about 15 hours and 454 g.
- **Plate 2:** both front halves and the nut plugs, about 13¼ hours and 398 g.

The two right halves are flipped upside down (panel side on the bed), so nothing needs supports. Change
the filament profile if you use a different PETG, then slice and print each plate.

- **Orientation:** the STLs are already oriented **castor face down**, with the panel side up. The plugs are
  already laid on a flat face. Print the left halves and plugs as they come; flip the right halves (see
  Supports).
- **Plates:** one front half and one rear half fit on a 256 × 256 mm plate together (192 wide, 80 + 118 deep).
  So the bars take two plates, plus a small one for the plugs, or put the plugs alongside.
- **Supports:**
  - **Left halves:** none needed.
  - **Right halves:** these carry the upper half of the centre joint, which overhangs as they come.
    Flip each right half upside down in the slicer (panel side on the bed); it then needs no supports.
    The engraved label, pockets and nut wells end up on the bed side and bridge cleanly. The ready-made
    project already has them flipped. (The floor of the front bar's logo-light pocket belongs to the
    front left half, and the RGB-plug pocket is closed on all sides, so nothing on the flipped front
    right half hangs off its front face.)
  - **Plugs:** no supports.
- **Material:** PETG. It's tougher than PLA if a castor drops off a step, takes heat better, and creeps less
  under a permanent load. Dry it first if it has been sitting out, because wet PETG strings inside the hex
  wells.

| Setting | Bars | Plugs |
|---|---|---|
| Filament profile | Bambu PETG HF / Generic PETG | same |
| Build plate | Textured PEI (or smooth PEI + glue stick) | same |
| Layer height | 0.20 mm | 0.20 mm |
| Wall loops | 5 | 2 |
| Top / bottom shells | 5 / 5 | 3 / 3 |
| Sparse infill | 40 % gyroid | 100 % |
| Supports | Off (right halves flipped) | Off |
| Brim | Off (on if corners lift) | Off |

Each half is about 300–365 cm³. Expect roughly 1.1–1.3 kg of filament for all four.

### Check the prints

- [ ] An M5 nut drops into every hex well and lap pocket by hand and can't spin.
- [ ] The plugs slide into the castor wells and sit below the top face, not proud of it.
- [ ] The two halves of each bar seat flat on each other at the joint, with no rocking.
- [ ] A test bolt passes freely through each castor hole and case-screw hole.

If the nuts are tight, raise `NUT_AF` in `bars_build.py` and rebuild. If the plugs are tight, raise `PLUG_FIT`.

## Assembly

The case stays upright. Jack it up and fit everything from below; nothing inside the case needs to come
out. Do one bar at a time.

![Top of a bar half with the castor nut wells, and the plugs](images/v3_nut_wells.png)

1. **Remove the old parts.** Take off the v2 inserts (or the aluminium feet) and keep the original screws.
2. **Join the halves** on the floor.
   - Lay the left half top-up (labels up). Set the right half on it, so the right half's joint rests on
     top of the left half's joint and the holes line up.
   - Drop 4 M5 nuts into the hex pockets on top of the joint.
   - Bolt the halves together from below with 4 × M5×20 + washer, with the joint over a table edge. Tighten
     until snug.
3. **Load the castor nuts.**
   - With the bar top-up, drop an M5 nut into each of the 8 hex wells.
   - Push a plug in on top of each nut.
   - From here on keep the bar level, or tape over the wells, so nothing falls out. Remove any tape
     before the bar goes up, or it will stop the bar seating flat against the panel.
4. **Clear the filter (rear bar only).** Slide the bottom dust filter about 70 mm forward, or take it out.
5. **Screw the bar to the case.**
   - Lift the bar up flat against the bottom panel. The labels face up and the pockets line up with the
     logo light and plug (front) or the stud (rear).
   - Fit the 3 original screws per corner up through the counterbores.
   - **Front bar:** the short 6 mm screw goes in the forward-most hole at each corner.
6. **Bolt on the castors.**
   - Use M5×10 + washer, up through the castor plate into the captive nuts. The castor plate's long side
     runs across the case, sticking out past the side.
   - The two outer nuts are outside the case, so the panel doesn't hold them: press their plugs down with
     a finger until each bolt catches.
   - Tighten until snug, then about ¼ turn more. Over-tightening crushes the 2.8 mm of plastic under
     each nut.
   - The castor plate covers the case-screw counterbores at that corner, so step 5 must be done first.
7. Repeat for the other bar, then lower the case.

## Customising

Every dimension is a named parameter at the top of [`bars_build.py`](bars_build.py), including:
- castor plate size, bolt pattern and position;
- bar thickness and depth;
- nut and plug fit clearances (`NUT_AF`, `NUT_T`, `PLUG_FIT`);
- the case screw positions and the pockets for things under the panel.

Rebuild with FreeCAD 1.x:

```sh
FreeCADCmd "$PWD/bars_build.py"
# Flatpak FreeCAD:
flatpak run --command=FreeCADCmd org.freecad.FreeCAD "$PWD/bars_build.py"
```

This rewrites the bar and plug files in `stl/` and `step/`.

## Design tools

The checking scripts need Lian Li's case STEP in `case/`, see [case/README.md](case/README.md). It isn't
included because it's Lian Li's file and about 69 MB. The scripts in `build/` contain absolute paths
from the machine they were written on; edit those before running them elsewhere.

```sh
FreeCADCmd tools/import_case.py      # import the STEP once -> build/case.FCStd (~40 s)
FreeCADCmd tools/clearance_map.py    # map how far everything hangs below the bottom panel
FreeCADCmd build/fitcheck.py         # place the bars in the case and check for collisions
FreeCADCmd build/walls.py            # thinnest wall around each nut cavity
FreeCADCmd build/mesh_v3.py          # export meshes for the renders
blender -b --factory-startup --python tools/render_blender.py -- '<json>'   # renders in images/
python3 tools/stability.py           # tip-over angles and forces with the wheels turned inward
python3 tools/strength.py            # loads in the bars vs printed PETG strength
```

The fit check places all four halves against every part of the case below the panel. It finds no
collisions, apart from the loose dust filter in its original position.

Design and analysis were done with FreeCAD (Python), Blender and OpenSCAD.
