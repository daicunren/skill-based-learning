extends SceneTree
## Run with Godot 4 using --script mail_counter.gd. No external assets.
const Motion = preload("choice_motion.gd")
const ROUTES := [&"local", &"air", &"express"]
const NAMES := ["Local", "Air mail", "Express"]
const PAPER := Color("fff5da")
const INK := Color("192342")
const RED := Color("ee483b")
const GOLD := Color("ffbf2c")
const FUR := [Color("f79f49"), Color("ffefd2"), Color("91a9c7")]
const MAIL := [Color("4eddc3"), Color("65baff"), Color("ffb440")]

var ui := Motion.new()
var sheet := Node2D.new()
var font := ThemeDB.fallback_font
var reduced := false
var clock := 0.0
var ticket := 0


func _initialize() -> void:
	root.title = "Parcel Post"
	root.content_scale_size = Vector2i(960, 540)
	root.content_scale_mode = Window.CONTENT_SCALE_MODE_CANVAS_ITEMS
	root.content_scale_aspect = Window.CONTENT_SCALE_ASPECT_KEEP
	root.add_child(sheet)
	sheet.draw.connect(paint)
	root.window_input.connect(handle)
	root.close_requested.connect(quit)


func hit(p: Vector2) -> StringName:
	if not Rect2(60, 114, 840, 340).has_point(p):
		return &""
	return ROUTES[floori((p.x - 60) / 280)]


func choose(id: StringName) -> void:
	var request := ui.submit(id)
	if request != 0:
		ticket = request


func handle(event: InputEvent) -> void:
	if event is InputEventMouseMotion:
		ui.aim(hit(event.position))
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		choose(hit(event.position))
	if event is InputEventKey and event.pressed and not event.echo:
		var i := ROUTES.find(ui.focus)
		match event.keycode:
			KEY_LEFT: ui.aim(ROUTES[2 if i < 0 else posmod(i - 1, 3)])
			KEY_RIGHT, KEY_TAB: ui.aim(ROUTES[(i + 1) % 3])
			KEY_1, KEY_2, KEY_3: choose(ROUTES[event.keycode - KEY_1])
			KEY_ENTER, KEY_SPACE: choose(ui.focus)
			KEY_M: reduced = not reduced
			KEY_R: ui.reset()
			KEY_ESCAPE: quit()


func _process(delta: float) -> bool:
	clock += delta
	ui.advance(delta, reduced)
	# Illustrate a short wait for a reply. A real game supplies its own result.
	if ui.state == Motion.PENDING and ui.age >= 0.18:
		ui.resolve(ticket, true)
	sheet.queue_redraw()
	return false


func disk(at: Vector2, r: float, color: Color, border := 0.0) -> void:
	if border > 0:
		sheet.draw_circle(at, r + border, INK, true, -1, true)
	sheet.draw_circle(at, r, color, true, -1, true)


func shape(points: PackedVector2Array, color: Color, edge := 0.0) -> void:
	sheet.draw_colored_polygon(points, color)
	if edge > 0:
		points.append(points[0])
		sheet.draw_polyline(points, INK, edge, true)


func text(label: String, at: Vector2, size: int, color: Color, weight := 0) -> void:
	var base := at + Vector2(-160, size * 0.34)
	if weight > 0:
		sheet.draw_string_outline(font, base, label, HORIZONTAL_ALIGNMENT_CENTER, 320, size, weight, color)
	sheet.draw_string(font, base, label, HORIZONTAL_ALIGNMENT_CENTER, 320, size, color)


func paint() -> void:
	sheet.draw_rect(Rect2(0, 0, 960, 540), Color("b6e6ed"))
	for x in range(0, 961, 48):
		sheet.draw_line(Vector2(x, 0), Vector2(x, 460), Color("9cdbe4"), 2)
	sheet.draw_rect(Rect2(0, 0, 960, 108), INK)
	for i in range(-1, 22):
		var x := i * 48
		shape([Vector2(x, 108), Vector2(x+35, 108), Vector2(x+24, 120), Vector2(x-11, 120)], PAPER if i % 2 else RED)
	var headline: String = ["Pick a route", "Sending…", "Sent!"][ui.state]
	text(headline, Vector2(480, 55), 44, PAPER, 2)
	for d in [-1, 1]:
		for n in 3:
			var a := Vector2(480 + d * (175 + 12 * n), 41 + 15 * n)
			sheet.draw_line(a, a + Vector2(d * (72 - 18 * n), 0), GOLD, 8)
	for i in ROUTES.size():
		courier(i)
	sheet.draw_rect(Rect2(0, 454, 960, 86), INK)
	sheet.draw_rect(Rect2(0, 454, 960, 10), GOLD)
	text("1–3   Select", Vector2(195, 500), 20, PAPER)
	text("M   Reduced motion " + ("on" if reduced else "off"), Vector2(480, 500), 20, PAPER)
	text("R   Reset", Vector2(765, 500), 20, PAPER)


func courier(i: int) -> void:
	var id: StringName = ROUTES[i]
	var active := ui.focus == id
	var waiting := active and ui.state == Motion.PENDING
	var won := active and ui.state == Motion.CONFIRMED
	var lift := ui.lift(id)
	var motion := 0.0 if reduced else 1.0
	var land := sin(PI * minf(1.0, ui.age / 0.21)) * motion if won else 0.0
	var press := (1.0 - smoothstep(0.0, 0.16, ui.age)) * motion if waiting else 0.0
	var look := clampi(ROUTES.find(ui.focus) - i, -1, 1) if ui.focus != &"" else 0
	var fur: Color = FUR[i]
	var x := 200.0 + 280.0 * i
	var y := 270.0 + motion * 2 * sin(clock * 3 + i) - 15 * lift + 7 * land
	sheet.draw_set_transform(Vector2(x, y), 0.06 * look * motion)
	for d in [-1, 1]:
		shape([Vector2(d*90, -9), Vector2(d*83, -93), Vector2(d*8, -33)], fur, 6)
		shape([Vector2(d*77, -33), Vector2(d*75, -70), Vector2(d*43, -38)], RED)
	disk(Vector2.ZERO, 87, fur, 5)
	disk(Vector2(0, 25), 50, PAPER)
	for d in [-1, 1]:
		for n in 2:
			var a := Vector2(d*63, 6+n*10)
			sheet.draw_line(a, a + Vector2(42*d, -7+14*n), INK, 4, true)
		var eye := Vector2(d*34, -9)
		if won or (not reduced and fmod(clock + i * 0.83, 3.4) < 0.095):
			sheet.draw_arc(eye, 11, PI, TAU, 14, INK, 5, true)
		else:
			disk(eye + Vector2(look * 6, 0), 10, INK)
			disk(eye + Vector2(look * 6 + 2, -3), 3, PAPER)
		sheet.draw_arc(Vector2(11*d, 9), 11, 0, PI, 14, INK, 4, true)
	disk(Vector2(0, 5), 6, INK)
	shape([Vector2(-58,-78), Vector2(-39,-106), Vector2(38,-106), Vector2(58,-78), Vector2(41,-59), Vector2(-41,-59)], INK)
	disk(Vector2(0, -85), 10, GOLD)
	sheet.draw_line(Vector2(-38,-68), Vector2(38,-68), RED, 6)
	# Envelope and paws share one local transform throughout the press.
	var center := Vector2(x, 386 - 24 * lift + 11 * land + 5 * press)
	sheet.draw_set_transform(center, (i - 1) * 0.035 * motion * (1 - lift), Vector2(1, 1 - 0.075 * press))
	if active:
		sheet.draw_rect(Rect2(-126, -64, 252, 128), INK, false, 14)
		sheet.draw_rect(Rect2(-126, -64, 252, 128), GOLD, false, 8)
	sheet.draw_rect(Rect2(-115, -54, 230, 108), MAIL[i])
	sheet.draw_rect(Rect2(-115, -54, 230, 108), INK, false, 5)
	shape([Vector2(-114,-53), Vector2(114,-53), Vector2(0,-1)], PAPER, 4)
	for d in [-1,1]:
		disk(Vector2(115*d, 14), 19, fur, 4)
		for n in [-1,1]:
			sheet.draw_line(Vector2(111*d, 14+n*5), Vector2(98*d, 14+n*5), INK, 3)
	text(NAMES[i], Vector2(0, 23), 24, INK, 1)
	disk(Vector2(0, -30), 20, RED if won else INK)
	var mark := "…" if waiting else str(i + 1)
	text("✓" if won else mark, Vector2(0, -30), 24, PAPER, 1)
	sheet.draw_set_transform(Vector2.ZERO)
