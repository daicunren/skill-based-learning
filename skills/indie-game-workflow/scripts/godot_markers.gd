# Run in a disposable Godot import project with a trusted GLB. See engine-transfer.md.
extends SceneTree

func _initialize():
    run_check.call_deferred()

func run_check():
    # Fail closed on a script error, even with --quit-after.
    quit(2)
    if check():
        quit(0)

func reject(reason):
    printerr("Marker check failed: ", reason)
    return false

func check():
    var args = OS.get_cmdline_user_args()
    if args.size() != 2 or not args[0].begins_with("res://") or not args[0].ends_with(".glb"):
        return reject("Expected -- res://asset.glb path/to/markers.json")
    var spec = JSON.parse_string(FileAccess.get_file_as_string(args[1]))
    if not spec is Dictionary or spec.frames.size() < 2 or spec.names.is_empty():
        return reject("Empty reference")
    if spec.fps <= 0 or spec.tolerance <= 0 or not is_finite(spec.tolerance) or not is_finite(spec.fps):
        return reject("Bad tolerance or rate")
    var resource = load(args[0])
    if not resource is PackedScene:
        return reject("Import the GLB first")
    var model = resource.instantiate()
    root.add_child(model)
    var players = model.find_children("*", "AnimationPlayer", true, false)
    if players.size() != 1:
        return reject("Expected exactly one AnimationPlayer")
    var player = players[0]
    if not player.has_animation(spec.clip):
        return reject(["Missing take", spec.clip, player.get_animation_list()])
    var clip = player.get_animation(spec.clip)
    if abs(clip.length - (spec.frames.size() - 1) / spec.fps) > 0.0001:
        return reject(["Check take range and offset", clip.length])
    var markers = []
    for label in spec.names:
        var hits = model.find_children("*", "Node3D", true, false).filter(
            func(node): return str(node.name) == label)
        if hits.size() != 1:
            return reject(["Ambiguous or missing marker", label])
        markers.append(hits[0])
    player.play(spec.clip)
    var worst = {"error": -1.0}
    for i in spec.frames.size():
        player.seek(i / spec.fps, true)
        var row = spec.frames[i]
        if row.size() != markers.size():
            return reject("Marker count mismatch")
        for j in row.size():
            var xyz = row[j]
            var expected = Vector3(xyz[0], xyz[1], xyz[2])
            var distance = markers[j].global_position.distance_to(expected)
            if not is_finite(distance):
                return reject("Invalid position")
            if distance > worst.error:
                worst = {"error": distance, "frame": int(spec.start) + i, "marker": spec.names[j]}
    print(JSON.stringify({"frames": spec.frames.size(), "markers": markers.size(),
        "worst": worst, "passed": worst.error <= spec.tolerance}))
    return worst.error <= spec.tolerance
