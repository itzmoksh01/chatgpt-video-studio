import bpy
import math
import os
from mathutils import Vector

out = os.environ.get("STUDIO_OUTPUT", "output/blender-demo.mp4")
width = int(os.environ.get("STUDIO_WIDTH", "1280"))
height = int(os.environ.get("STUDIO_HEIGHT", "720"))
fps = int(os.environ.get("STUDIO_FPS", "24"))
duration = float(os.environ.get("STUDIO_DURATION", "4"))
frames = max(2, int(fps * duration))

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

# A procedural studio scene: animated metallic cube, floor, camera and soft lights.
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -1.15))
floor = bpy.context.object
floor.name = "Studio Floor"
floor_mat = bpy.data.materials.new("Midnight Floor")
floor_mat.diffuse_color = (0.018, 0.025, 0.045, 1)
floor.data.materials.append(floor_mat)

bpy.ops.mesh.primitive_cube_add(size=1.8, location=(0, 0, 0))
cube = bpy.context.object
cube.name = "Hero Object"
bev = cube.modifiers.new("Soft bevels", "BEVEL")
bev.width = 0.12
bev.segments = 5
cube.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
mat = bpy.data.materials.new("Warm Titanium")
mat.diffuse_color = (0.62, 0.42, 0.18, 1)
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs["Base Color"].default_value = (0.62, 0.42, 0.18, 1)
bsdf.inputs["Metallic"].default_value = 0.72
bsdf.inputs["Roughness"].default_value = 0.24
cube.data.materials.append(mat)

bpy.ops.object.camera_add(location=(4.8, -7.5, 3.5))
camera = bpy.context.object
camera.rotation_euler = (Vector((0, 0, 0)) - camera.location).to_track_quat("-Z", "Y").to_euler()
bpy.context.scene.camera = camera
camera.data.lens = 52

def area_light(name, loc, power, size, color):
    bpy.ops.object.light_add(type="AREA", location=loc)
    light = bpy.context.object
    light.name = name
    light.data.energy = power
    light.data.shape = "DISK"
    light.data.size = size
    light.data.color = color
    light.rotation_euler = (Vector((0, 0, 0)) - light.location).to_track_quat("-Z", "Y").to_euler()

area_light("Key Softbox", (2, -4, 6), 1100, 5, (1.0, 0.78, 0.52))
area_light("Cool Rim", (-4, 1, 3), 1400, 4, (0.35, 0.55, 1.0))
area_light("Top Fill", (1, 4, 5), 900, 3, (1.0, 1.0, 1.0))

scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = frames
scene.render.fps = fps
scene.render.resolution_x = width
scene.render.resolution_y = height
scene.render.resolution_percentage = 100
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
scene.render.filepath = out
scene.render.film_transparent = False
scene.world.color = (0.025, 0.025, 0.04)
scene.view_settings.view_transform = "Standard"

cube.rotation_euler = (0, 0, 0)
cube.keyframe_insert(data_path="rotation_euler", frame=1)
cube.rotation_euler = (math.radians(12), math.radians(18), math.radians(360))
cube.keyframe_insert(data_path="rotation_euler", frame=frames)
cube.location.z = 0
cube.keyframe_insert(data_path="location", frame=1)
cube.location.z = 0.35
cube.keyframe_insert(data_path="location", frame=frames//2)
cube.location.z = 0
cube.keyframe_insert(data_path="location", frame=frames)

scene.render.image_settings.color_mode = "RGB"
bpy.ops.render.render(animation=True)
print("BLENDER_RENDER_COMPLETE", out)
