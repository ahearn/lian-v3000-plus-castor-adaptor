# Workbench render of STL meshes from build/ (case coords, Y up).  Run:
#   blender -b --factory-startup --python tools/render_blender.py -- '<json>'
# json: {"parts": [["m_inserts.stl", "#c8a165"], ...], "eye": [x,y,z], "target": [x,y,z], "lens": 40,
#        "res": [w,h], "out": "images/name.png"}   (eye/target in case coords; out relative to repo root)
import bpy, sys, os, json, mathutils
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = json.loads(sys.argv[sys.argv.index("--") + 1])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
for f, col in args["parts"]:
    bpy.ops.wm.stl_import(filepath=os.path.join(ROOT, "build", f), forward_axis='NEGATIVE_Z', up_axis='Y')
    o = bpy.context.selected_objects[0]
    c = tuple(int(col[i:i + 2], 16) / 255 for i in (1, 3, 5))
    mat = bpy.data.materials.new(f); mat.diffuse_color = c + (1,); o.data.materials.append(mat)
sc.render.engine = 'BLENDER_WORKBENCH'
sh = sc.display.shading; sh.color_type = 'MATERIAL'; sh.light = 'STUDIO'; sh.show_cavity = True; sh.show_object_outline = True
sc.render.resolution_x, sc.render.resolution_y = args.get("res", [1400, 900])
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
fc = lambda v: mathutils.Vector((v[0], -v[2], v[1]))     # case (Y up) -> blender (Z up)
loc, tgt = fc(args["eye"]), fc(args["target"])
cam.location = loc; cam.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = args.get("lens", 50); cam.data.clip_end = 5000
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (1, 1, 1)
sc.render.filepath = os.path.join(ROOT, args["out"]); bpy.ops.render.render(write_still=True)
