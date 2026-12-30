"""A true round body, two lines of longitude that meet at the poles, and the equator."""
from softstone_icons.parts import *

LUCIDE = 'globe'
CATEGORY = 'code'
TAGS = 'world, web, internet, language, earth'
STATUS = 'approved'
CURVE = 'a globe is a ball, with our curve it is a window or a screen'
ALLOWED = {'white': 'round lines that meet the rim near the pole end in a wedge, as on every globe'}


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)), line((1.5, 12), (22.5, 12), heavy=2),
        line(arc(19.5, 12, 12.5, 125, 235), filled=[arc(19.5, 12, 12.5, 142, 218)]),
        line(arc(4.5, 12, 12.5, -55, 55), filled=[arc(4.5, 12, 12.5, -38, 38)]),
    )
