"""A sheet with two folds. Filled, the white of the folds stops just before the edge, so the sheet stays one piece."""
from softstone_icons.parts import *

LUCIDE = 'map'
CATEGORY = 'things'
TAGS = 'atlas, plan, location, navigate'
STATUS = 'approved'


def draw():
    a, b = 8.2, 15.8
    return Icon(
        body([(1.5, 5.2, 2.4), (a, 1.6, 2), (b, 5.4, 2), (22.5, 1.8, 2.4), (22.5, 18.8, 2.4), (b, 22.4, 2),
              (a, 18.6, 2), (1.5, 22.2, 2.4)]),
        line((a, 2.8), (a, 17.8), hinge=(.9, .9)), line((b, 6.2), (b, 21.2), hinge=(.9, .9)),
    )
