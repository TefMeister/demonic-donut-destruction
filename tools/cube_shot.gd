## One picture of a cube model from the game, for the asset cards: orthographic, seen the same way round as
## meshy_shot.py sees the Meshy model. Run with the game folder as the project:
##   godot --path <game folder> -s <this file> -- <out.png> <cube model name> <view: gun|front> [size px]
## A gun lies barrel along -z in the game: its left side is seen from -x. A character faces +z.
extends SceneTree

const Cubes := preload("res://cubes.gd")

func _initialize() -> void:
	var args := OS.get_cmdline_user_args()
	var out := args[0]
	var model_name := args[1]
	var view := args[2]
	var size := int(args[3]) if args.size() > 3 else 900
	root.size = Vector2i(size, int(size * 0.78))
	var world := Node3D.new()
	root.add_child(world)
	var env := WorldEnvironment.new()
	env.environment = Environment.new()
	env.environment.background_mode = Environment.BG_COLOR
	env.environment.background_color = Color(0.32, 0.34, 0.4)
	env.environment.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.environment.ambient_light_color = Color(0.75, 0.75, 0.8)
	env.environment.ambient_light_energy = 0.7
	world.add_child(env)
	var sun := DirectionalLight3D.new()
	sun.rotation_degrees = Vector3(-40, -30, 0)
	sun.light_energy = 1.1
	world.add_child(sun)
	var m := Cubes.make(model_name)
	world.add_child(m)
	var box := AABB()
	var first := true
	for c in m.get_children():
		if c is MeshInstance3D:
			var b: AABB = (c as MeshInstance3D).transform * (c as MeshInstance3D).get_aabb()
			box = b if first else box.merge(b)
			first = false
	var ctr := box.get_center()
	var ext := maxf(box.size.x, maxf(box.size.y, box.size.z))
	var wide := maxf(box.size.x, box.size.z)
	var frame := maxf(wide, box.size.y / 0.78) * 1.12         # the picture's width in metres
	var cam := Camera3D.new()
	cam.projection = Camera3D.PROJECTION_ORTHOGONAL
	cam.size = frame * 0.78                         # Godot's size is the height
	cam.far = ext * 20.0
	world.add_child(cam)
	var yaw := deg_to_rad(0.0 if view == "gun" else 25.0)
	var pitch := deg_to_rad(8.0 if view == "gun" else 10.0)
	var d := ext * 4.0
	var dir: Vector3
	if view == "gun":                               # from the gun's left side (-x), turned like the Meshy picture
		dir = Vector3(-cos(yaw) * cos(pitch), sin(pitch), -sin(yaw) * cos(pitch))
	else:                                           # from the front (+z), a little to its right, as Meshy's camera
		dir = Vector3(-sin(yaw) * cos(pitch), sin(pitch), cos(yaw) * cos(pitch))
	cam.look_at_from_position(ctr + dir * d, ctr, Vector3.UP)
	cam.current = true
	for i in 6:
		await process_frame
	root.get_texture().get_image().save_png(out)
	print("cube_shot: wrote ", out)
	quit()
