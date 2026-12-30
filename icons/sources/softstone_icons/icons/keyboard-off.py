"""Off: two keys above the slash and a long one below it, the white runs along its lower side only."""
from softstone_icons.parts import *

LUCIDE = 'keyboard-off'
CATEGORY = 'code'
TAGS = 'no typing, disabled, keys, input'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 22.5, 19.5, FIRM, FIRM, .3, 4)),
        clear([(0, 0), (24, 24), (22.1, 25.9), (-1.9, 1.9)]),
        dot(14.3, 9.1, 1.08), dot(17.95, 9.1, 1.08), line((5.4, 14.8), (8.4, 14.8)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
