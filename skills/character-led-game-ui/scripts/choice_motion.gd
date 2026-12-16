extends RefCounted
## One decision at a time. Keep this instance alive across round resets.
## Gameplay decides what is legal, what happened, and when another choice opens.

enum { OPEN, PENDING, CONFIRMED }

var state := OPEN
var focus: StringName = &""
var age := 0.0
var _generation := 0
var _spring := {}


func reset() -> void:
	_generation += 1
	state = OPEN
	focus = &""
	age = 0.0


func aim(id: StringName) -> void:
	if state == OPEN:
		focus = id


func submit(id: StringName) -> int:
	if id == &"" or state != OPEN:
		return 0
	focus = id
	state = PENDING
	age = 0.0
	_generation += 1
	return _generation


func resolve(ticket: int, accepted: bool) -> bool:
	if state != PENDING or ticket != _generation:
		return false
	state = CONFIRMED if accepted else OPEN
	age = 0.0
	return true


func advance(delta: float, reduced := false) -> void:
	age += maxf(0.0, delta)
	if reduced:
		_spring.clear()
		return
	if focus != &"" and not _spring.has(focus):
		_spring[focus] = Vector2.ZERO
	# Vector2 stores displacement and velocity. Substep only the visual motion.
	var dt := clampf(delta, 0.0, 0.05)
	var steps := maxi(1, ceili(dt * 144.0))
	var h := dt / steps
	for id in _spring.keys():
		var goal := 1.0 if id == focus else 0.0
		var s: Vector2 = _spring[id]
		for n in steps:
			s.y += (760.0 * (goal - s.x) - 38.0 * s.y) * h
			s.x += s.y * h
		if goal == 0.0 and s.length_squared() < 0.00001:
			_spring.erase(id)
		else:
			_spring[id] = s


func lift(id: StringName) -> float:
	var s: Vector2 = _spring.get(id, Vector2.ZERO)
	return clampf(s.x, 0.0, 1.1)
