"""One picture of a Meshy model, for the asset cards: textured, lit, orthographic, from its left side (a gun) or a
little to the side of its front (a character). Runs in Blender with no window:

    blender -b --factory-startup -P meshy_shot.py -- <meshy.glb> <out.png> <view: gun|front> [size px]

The camera looks from Blender's -Y (where Meshy puts a model's front, and a gun's left side), so the Meshy model and
its cube twin (cube_shot.gd) are seen the same way round."""
import math
import sys

import bpy
import mathutils

argv = sys.argv[sys.argv.index("--") + 1:]
SRC, OUT, VIEW = argv[0], argv[1], argv[2]
SIZE = int(argv[3]) if len(argv) > 3 else 900
YAW = {"gun": 0.0, "front": 25.0}[VIEW]
PITCH = {"gun": 8.0, "front": 10.0}[VIEW]

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
scn = bpy.context.scene
meshes = [o for o in scn.objects if o.type == "MESH"]
mn = mathutils.Vector((1e9,) * 3)
mx = -mn
for o in meshes:
    for c in o.bound_box:
        w = o.matrix_world @ mathutils.Vector(c)
        mn = mathutils.Vector(map(min, mn, w))
        mx = mathutils.Vector(map(max, mx, w))
ctr = (mn + mx) / 2
ext = max(mx - mn)

try:
    scn.render.engine = "BLENDER_EEVEE_NEXT"
except TypeError:
    scn.render.engine = "BLENDER_EEVEE"
scn.render.resolution_x = SIZE
scn.render.resolution_y = int(SIZE * 0.78)
scn.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w")
scn.world = world
world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (0.32, 0.34, 0.4, 1.0)          # the same grey-blue as the cube pictures
bg.inputs[1].default_value = 1.0

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
scn.collection.objects.link(cam)
scn.camera = cam
cam.data.type = "ORTHO"
cam.data.ortho_scale = max(max(mx.x - mn.x, mx.y - mn.y), (mx.z - mn.z) / 0.78) * 1.12   # the picture's width
a, p = math.radians(YAW), math.radians(PITCH)
d = ext * 4.0
cam.location = ctr + mathutils.Vector((d * math.sin(a) * math.cos(p), -d * math.cos(a) * math.cos(p), d * math.sin(p)))
cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.clip_end = d * 4

sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
scn.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
sun.data.energy = 3.0
scn.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("meshy_shot: wrote", OUT)
