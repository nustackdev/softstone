"""The globe with an x in the lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'globe-x'
CATEGORY = 'things'
TAGS = 'no internet, offline, blocked site, no web'
STATUS = 'approved'
CURVE = 'a globe is a ball, with our curve it is a window or a screen'
ALLOWED = {'white': 'round lines that meet the rim near the pole end in a wedge, as on every globe'}


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)), line((1.5, 12), (22.5, 12), heavy=2),
        line(arc(19.5, 12, 12.5, 125, 235), filled=[arc(19.5, 12, 12.5, 142, 218)]),
        line(arc(4.5, 12, 12.5, -55, 55), filled=[arc(4.5, 12, 12.5, -38, 38)]),
        clear(box(11.5, 10.7, 27, 27, 1.2, 0, 0, 0)), badge('x', 14, 14),
    )
