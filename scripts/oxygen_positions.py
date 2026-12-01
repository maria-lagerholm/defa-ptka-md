# Work out where the three oxygens sit around the sulfur of Cys90.
import math

from vectors import subtract, unit, cross

BOND_LENGTH = 1.45
BOND_ANGLE = 106.0
TURNS = [60.0, 180.0, 300.0]


def oxygen_positions(ca, cb, sg):
    axis = unit(subtract(sg, cb))
    side = unit(cross(axis, subtract(ca, cb)))
    back = cross(axis, side)
    tilt = math.radians(180.0 - BOND_ANGLE)
    positions = []
    for turn in TURNS:
        angle = math.radians(turn)
        position = []
        for i in range(3):
            around = math.cos(angle) * -back[i] + math.sin(angle) * side[i]
            direction = math.cos(tilt) * axis[i] + math.sin(tilt) * around
            position.append(sg[i] + BOND_LENGTH * direction)
        positions.append(position)
    return positions
