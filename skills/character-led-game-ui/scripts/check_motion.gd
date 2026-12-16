extends SceneTree
## Run with godot --headless --script check_motion.gd from the scripts folder.
const Motion = preload("choice_motion.gd")
var failed := 0


func check(ok: bool, reason: String) -> void:
	if not ok:
		push_error(reason)
		failed += 1


func _initialize() -> void:
	for fps in [30, 60, 120]:
		var m := Motion.new()
		var dt := 1.0 / float(fps)
		m.aim(&"one")
		for frame in roundi(0.1 * fps):
			m.advance(dt)
		var before := m.lift(&"one")
		m.aim(&"two")
		check(m.focus == &"two" and before > 0.5 and m.lift(&"one") == before, "Focus must change before pose")
		m.advance(dt)
		m.aim(&"one")
		for frame in fps:
			m.advance(dt)
		check(absf(m.lift(&"one") - 1.0) < 0.001 and m.lift(&"two") < 0.001, "Did not settle")
		m.advance(0.6, true)
		check(m.lift(&"one") == 0.0 and m.focus == &"one", "Reduced motion lost selection")
		var a := m.submit(&"two")
		check(a > 0 and m.submit(&"one") == 0, "Duplicate accepted")
		m.aim(&"three")
		m.advance(3.0)
		check(m.focus == &"two" and m.state == Motion.PENDING, "Wait changed the outcome")
		check(m.resolve(a, false) and m.state == Motion.OPEN, "Rejection blocked retry")
		var b := m.submit(&"one")
		m.reset()
		var c := m.submit(&"three")
		check(not m.resolve(b, true) and m.state == Motion.PENDING, "Old reply crossed reset")
		check(m.resolve(c, true) and m.state == Motion.CONFIRMED, "Confirmation missed")
		check(not m.resolve(c, true) and m.submit(&"two") == 0, "Double celebration")
		m.reset()
		check(m.submit(&"") == 0 and m.state == Motion.OPEN, "Empty hit")
	print("Choice motion, 30/60/120 Hz. Failures = ", failed)
	quit(int(failed != 0))
