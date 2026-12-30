"""A long and a short bar on one level axis: `align-center-vertical` on its side. Filled, the axis runs on in white
through both, and stops short of their outer edges, so each bar stays one piece."""
from softstone_icons.parts import *

LUCIDE = 'align-center-horizontal'
CATEGORY = 'layout'
TAGS = 'align middle, objects, axis, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        [line((left, 12), (right, 12)) for left, right in ((1, 4), (9.5, 14.5), (20, 23))],
        body(box(3, 1.5, 10.5, 22.5, 2.4)), body(box(13.5, 5, 21, 19, 2.4, 2.4, 3.4, 2.4)),
        line((3, 12), (10.5, 12), hinge=(1.8, 0)), line((13.5, 12), (21, 12), hinge=(0, 1.8)),
        seam((9, 12), (15, 12), longer=0),
    )
