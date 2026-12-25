from pyrobx import *

language("ru.json")

run("radiation/1.py").speed = 4

DX = [1, 0, -1, 0]
DY = [0, 1, 0, -1]
OPP = [2, 3, 0, 1]


def move_dir(d):
    if d == 0:
        rt()

    elif d == 1:
        dn()

    elif d == 2:
        lt()

    else:
        up()


visited = {(0, 0)}
blocked = set()

stack = [[0, 0, 0, None]]

while stack:
    x, y, next_dir, back_dir = stack[-1]

    if wlt() and wdn():
        break

    if next_dir >= 4:
        stack.pop()

        if back_dir is not None:
            move_dir(back_dir)

        continue

    stack[-1][2] += 1
    d = next_dir

    nx = x + DX[d]
    ny = y + DY[d]

    if not (0 <= nx < 20 and 0 <= ny < 20):
        continue

    if (nx, ny) in visited or (nx, ny) in blocked:
        continue

    move_dir(d)

    if (nx, ny) == (19, 19):
        stop()

        break

    rad = get_radiation()

    if rad == 0.5:
        blocked.add((nx, ny))
        move_dir(OPP[d])

    else:
        visited.add((nx, ny))
        stack.append([nx, ny, 0, OPP[d]])

stop()
