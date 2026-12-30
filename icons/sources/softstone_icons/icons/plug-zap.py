"""The plug of unplug on the diagonal, and a bolt where the socket would be."""
from softstone_icons.parts import *

LUCIDE = 'plug-zap'
CATEGORY = 'code'
TAGS = 'charge, power, electricity, energy'
STATUS = 'approved'


def draw():
    def slant(points):
        return turn(move(points, 12, 12), -45)
    x, y = 18.1, 6.9
    bolt = dot(x, y, ink=True)
    half = [(x + 2.8, y - 8.7, .5), (x + 1, y - 1.7, .5), (x + 5, y - 1.7, .9)]
    shape = half + turn(half, 180, x, y)
    for i in (5, 3, 2, 0):
        shape = blunt(shape, i, 3.5 if i in (0, 3) else 1.1, 1)
    bolt.points = shape
    return Icon(
        body(slant(box(-11, -5.8, -3.2, 5.8, 5, 1, 1, 5))), line(*slant([(-14.4, 0), (-10, 0)]), ink=True),
        [line(*slant([(-4.2, y), (.8, y)]), ink=True) for y in (-2.7, 2.7)], bolt,
    )
