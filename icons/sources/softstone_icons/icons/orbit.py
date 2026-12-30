"""A round body, two halves of its true round orbit, and a small body in each gap."""
from softstone_icons.parts import *

LUCIDE = 'orbit'
CATEGORY = 'things'
TAGS = 'planet, space, solar system, satellite, revolve'
STATUS = 'approved'
CURVE = 'an orbit turns, with our curve it is a frame with four corners'


def draw():
    return Icon(
        body(wheel(12, 12, 4)),
        [[line(arc(12, 12, 10, 160 + a, 290 + a), heavy=2.4, filled=[arc(12, 12, 9.8, 160 + a, 290 + a)]),
          dot(*turn([(19.1, 4.9)], a)[0], 2.4)] for a in (0, 180)],
    )
