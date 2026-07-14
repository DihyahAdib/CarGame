import pyray as rl
from raylib import CAMERA_PERSPECTIVE, CAMERA_FREE
import random
import math

rl.init_window(1000, 700, "Car game")
rl.set_target_fps(120)

camera = rl.Camera3D()
camera.position = rl.Vector3(0.0, 10.0, 10.0)
camera.target = rl.Vector3(0.0, 0.0, 0.0)
camera.up = rl.Vector3(0.0, 1.0, 0.0)
camera.fovy = 90.0
camera.projection = CAMERA_PERSPECTIVE

player_pos = rl.Vector3(0.0, 0.5, 0.0)
player_speed = 8.0

def random_orb():
    return {
        "pos": rl.Vector3(random.uniform(-15, 15), 0.5, random.uniform(-15, 15)),
        "collected": False
    }

orbs = [random_orb() for _ in range(10)]
score = 0
spin = 0.0

while not rl.window_should_close():
    dt = rl.get_frame_time()
    spin += dt * 100

    move = rl.Vector3(0, 0, 0)
    if rl.is_key_down(rl.KeyboardKey.KEY_W):
        move.z -= 1
    if rl.is_key_down(rl.KeyboardKey.KEY_S):
        move.z += 1
    if rl.is_key_down(rl.KeyboardKey.KEY_A):
        move.x -= 1
    if rl.is_key_down(rl.KeyboardKey.KEY_D):
        move.x += 1

    length = math.sqrt(move.x**2 + move.z**2)
    if length > 0:
        move.x = (move.x / length) * player_speed * dt
        move.z = (move.z / length) * player_speed * dt

    player_pos.x += move.x
    player_pos.z += move.z

    player_pos.x = max(-19, min(19, player_pos.x))
    player_pos.z = max(-19, min(19, player_pos.z))

    camera.target = player_pos
    camera.position = rl.Vector3(player_pos.x, player_pos.y + 8.0, player_pos.z + 10.0)

    for orb in orbs:
        if not orb["collected"]:
            dx = player_pos.x - orb["pos"].x
            dz = player_pos.z - orb["pos"].z
            dist = math.sqrt(dx*dx + dz*dz)
            if dist < 1.0:
                orb["collected"] = True
                score += 1

    rl.begin_drawing()
    rl.clear_background(rl.RAYWHITE)

    rl.begin_mode_3d(camera)

    rl.draw_plane(rl.Vector3(0, 0, 0), rl.Vector2(40, 40), rl.LIGHTGRAY)
    rl.draw_grid(40, 1.0)

    rl.draw_cube(player_pos, 1.0, 1.0, 1.0, rl.BLUE)
    rl.draw_cube_wires(player_pos, 1.0, 1.0, 1.0, rl.DARKBLUE)

    for orb in orbs:
        if not orb["collected"]:
            bob_offset = math.sin(spin * 0.05 + orb["pos"].x) * 0.2
            pos = rl.Vector3(orb["pos"].x, 0.5 + bob_offset, orb["pos"].z)
            rl.draw_sphere(pos, 0.4, rl.GOLD)
            rl.draw_sphere_wires(pos, 0.4, 8, 8, rl.ORANGE)

    rl.end_mode_3d()

    rl.draw_text(f"SCORE: {score}/10", 10, 10, 24, rl.DARKGRAY)
    rl.draw_text("WASD to move, collect the orbs!", 10, 40, 18, rl.GRAY)

    if score == len(orbs):
        rl.draw_text("YOU WIN!", 400, 300, 40, rl.GREEN)

    rl.end_drawing()

rl.end_window()