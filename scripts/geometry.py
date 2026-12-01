# Distance, angle and torsion between points in space.
import math

from vectors import subtract, unit, cross


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def distance(a, b):
    difference = subtract(a, b)
    return math.sqrt(dot(difference, difference))


def angle(a, b, c):
    first = unit(subtract(a, b))
    second = unit(subtract(c, b))
    return math.degrees(math.acos(dot(first, second)))


def torsion(a, b, c, d):
    bond = unit(subtract(c, b))
    first = cross(subtract(a, b), bond)
    second = cross(subtract(d, c), bond)
    sine = dot(cross(first, second), bond)
    cosine = dot(first, second)
    return math.degrees(math.atan2(sine, cosine))
