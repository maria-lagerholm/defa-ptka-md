# Three small vector operations used by oxygen_positions.py.
import math


def subtract(a, b):
    result = []
    for i in range(3):
        result.append(a[i] - b[i])
    return result


def unit(a):
    length = math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
    result = []
    for i in range(3):
        result.append(a[i] / length)
    return result


def cross(a, b):
    x = a[1] * b[2] - a[2] * b[1]
    y = a[2] * b[0] - a[0] * b[2]
    z = a[0] * b[1] - a[1] * b[0]
    return [x, y, z]
