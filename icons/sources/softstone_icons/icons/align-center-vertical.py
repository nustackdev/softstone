"""A long and a short bar on one axis. Filled, the axis runs on in white through both, and stops short of their outer
edges, so each bar stays one piece."""
from softstone_icons.parts import *

LUCIDE = 'align-center-vertical'
CATEGORY = 'layout'
TAGS = 'align middle, objects, axis, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        [line((12, top), (12, low)) for top, low in ((1, 4), (9.5, 14.5), (20, 23))],
        body(box(1.5, 3, 22.5, 10.5, 2.4)), body(box(5, 13.5, 19, 21, 2.4, 2.4, 3.4, 2.4)),
        line((12, 3), (12, 10.5), hinge=(1.8, 0)), line((12, 13.5), (12, 21), hinge=(0, 1.8)),
        seam((12, 9), (12, 15), longer=0),
    )
