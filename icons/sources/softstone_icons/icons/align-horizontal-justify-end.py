"""A high and a low bar, packed against a guide at the right."""
from softstone_icons.parts import *

LUCIDE = 'align-horizontal-justify-end'
CATEGORY = 'layout'
TAGS = 'pack right, flex end, distribute, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((21.5, 1), (21.5, 23), filled=((21.1, 1), (21.1, 23)), heavy=2.8),
        body(box(1.5, 4.5, 8.5, 19.5, 2.4)), body(box(11, 7, 18, 17, 2.4)),
    )
