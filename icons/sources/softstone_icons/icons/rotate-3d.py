"""Two orbits, one upright and one lying, which ends in a head. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'rotate-3d'
CATEGORY = 'arrows'
TAGS = 'orbit, turn, spin, three dimensions'
STATUS = 'approved'
CURVE = 'the arrow turns round an orbit, a squircle stops it'


def draw():
    return Icon(
        line(Arc(12, 12, 5.2, 9.7, -28, -274), heavy=2.4),
        line(Arc(12, 12, 9.7, 5.2, -14, -308), (19.4, 15.5), heavy=2.4),
        line((15.1, 12.6), (19.9, 15.3, 2), (18.4, 20.6), heavy=2.4), sign=True,
    )
