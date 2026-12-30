"""One bar with equal room to the guides at both sides."""
from softstone_icons.parts import *

LUCIDE = 'align-horizontal-space-around'
CATEGORY = 'layout'
TAGS = 'distribute, justify, padding, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        [line((x, 1), (x, 23), filled=((f, 1), (f, 23)), heavy=2.8) for x, f in ((2.5, 2.9), (21.5, 21.1))],
        body(box(8, 6, 16, 18, 2.4)),
    )
