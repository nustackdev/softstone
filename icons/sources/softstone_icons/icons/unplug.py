"""A plug and its socket, pulled apart along the diagonal."""
from softstone_icons.parts import *

LUCIDE = 'unplug'
CATEGORY = 'code'
TAGS = 'disconnect, no connection, offline, power off'
STATUS = 'approved'


def draw():
    def slant(points):
        return turn(move(points, 12, 12), -45)
    return Icon(
        body(slant(box(-11, -5.8, -3.2, 5.8, 5, 1, 1, 5))),
        body(slant(box(3, -5.8, 10.8, 5.8, 1, 5, 5, 1))),
        line(*slant([(-14.4, 0), (-10, 0)]), ink=True), line(*slant([(9.8, 0), (14.4, 0)]), ink=True),
        [line(*slant([(-4.2, y), (.8, y)]), ink=True) for y in (-2.7, 2.7)],
    )
