"""One bar with equal room to the guides above and below."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-space-around'
CATEGORY = 'layout'
TAGS = 'distribute, justify, padding, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        [line((1, y), (23, y), filled=((1, f), (23, f)), heavy=2.8) for y, f in ((2.5, 2.9), (21.5, 21.1))],
        body(box(6, 8, 18, 16, 2.4)),
    )
