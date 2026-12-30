"""Two level and two upright lines that cross near their ends."""
from softstone_icons.parts import *

LUCIDE = 'frame'
CATEGORY = 'layout'
TAGS = 'artboard, canvas, crop, design'
STATUS = 'approved'


def draw():
    return Icon(
        [line((2, at), (22, at)) for at in (6, 18)],
        [line((at, 2), (at, 22)) for at in (6, 18)],
        sign=True,
    )
