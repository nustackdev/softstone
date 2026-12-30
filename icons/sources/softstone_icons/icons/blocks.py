"""Three blocks in one body and a loose one, apart and higher. Filled, two cuts come in from the left and from below and
stop before they meet: the three stay joined in the middle and no corner is lost."""
from softstone_icons.parts import *

LUCIDE = 'blocks'
CATEGORY = 'code'
TAGS = 'modules, components, build, extensions, widgets'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 6, 3), (10.75, 6, 2), (10.75, 13.25, .3), (18, 13.25, 2), (18, 22.5, 4), (1.5, 22.5, 3)]),
        line((1.5, 14.25), (9.75, 14.25), filled=((1.5, 14.25), (7.25, 14.25))),
        line((9.75, 14.25), (9.75, 22.5), filled=((9.75, 16.75), (9.75, 22.5))),
        body(box(14, 1.5, 22.5, 10, 2, 3, 2, 2)),
    )
