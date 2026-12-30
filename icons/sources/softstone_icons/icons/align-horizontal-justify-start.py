"""A high and a low bar, packed against a guide at the left."""
from softstone_icons.parts import *

LUCIDE = 'align-horizontal-justify-start'
CATEGORY = 'layout'
TAGS = 'pack left, flex start, distribute, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 1), (2.5, 23), filled=((2.9, 1), (2.9, 23)), heavy=2.8),
        body(box(6, 4.5, 13, 19.5, 2.4)), body(box(15.5, 7, 22.5, 17, 2.4)),
    )
