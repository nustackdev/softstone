"""The sign for radiation: three blades of 60 degrees, one of them straight down, around a disc."""
from softstone_icons.parts import *

LUCIDE = 'radiation'
CATEGORY = 'things'
TAGS = 'radioactive, nuclear, danger, warning, hazard'
STATUS = 'approved'
CURVE = 'a safety sign: its blades and its middle are pieces of circles'


X, Y = 12, 11.3


def at(r, a):
    return X + r * math.cos(math.radians(a)), Y + r * math.sin(math.radians(a))


def sector(near, far, half, tip):
    """a piece of a ring that points down, `half` its angle on the outside, `tip` on the inside"""
    return [(*at(near, 90 - tip), .7), (*at(far, 90 - half), (1.6, 1)), arc(X, Y, far, 96 - half, 84 + half),
            (*at(far, 90 + half), (1, 1.6)), (*at(near, 90 + tip), .7)]


def draw():
    middle = dot(X, Y)
    middle.points = wheel(X, Y, 2)
    blade, white = sector(4.2, 11, 30, 30), sector(5.9, 9, 17.2, 10.5)
    return Icon([body(turn(blade, 120 * k, X, Y), white=turn(white, 120 * k, X, Y)) for k in range(3)], middle)
