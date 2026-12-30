"""A wheel with five cabins, its hub on two legs."""
from softstone_icons.parts import *

LUCIDE = 'ferris-wheel'
CATEGORY = 'things'
TAGS = 'amusement park, fair, ride, carnival'
STATUS = 'approved'
CURVE = 'the wheel turns, with our curve it is a tile on legs'


def draw():
    x, y = 12, 11
    cabins = [line(*turn([(x, y - 9.8), (x, y - 5.4)], a, x, y), ink=True, heavy=2.8) for a in (-120, -60, 0, 60, 120)]
    return Icon(
        line(arc(x, y, 6.9, 146, 394), heavy=2.4), cabins,
        line((7.4, 21.8), (x, y), (16.6, 21.8)), line((5.8, 21.8), (18.2, 21.8)),
        dot(x, y, 2.2),
    )
