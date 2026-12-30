"""The sign for biohazard: three open rings that grow out of a small one, and a piece of the ring behind in each."""
from softstone_icons.parts import *

LUCIDE = 'biohazard'
CATEGORY = 'things'
TAGS = 'danger, virus, toxic, warning, infection'
STATUS = 'approved'
CURVE = 'a safety sign: its horns are pieces of circles'
ALLOWED = {'thick': 'two horns leave each spoke side by side'}


X, Y = 12, 12.4


def draw():
    d = 6
    r = d * math.sin(math.radians(60))
    third = [
        line(turn([(X, Y - 1.9)], 120, X, Y)[0], arc(X, Y - d, r, 30, -38), heavy=2.4),
        line(turn([(X, Y - 1.9)], 240, X, Y)[0], arc(X, Y - d, r, 150, 218), heavy=2.4),
        line(arc(X, Y, 6.3, -106, -74), heavy=2.4),
    ]
    return Icon(line(*wheel(X, Y, 1.9), closed=True, heavy=2),
                [line(*turn(p.points, 120 * k, X, Y), **p.more) for k in range(3) for p in third], sign=True)
