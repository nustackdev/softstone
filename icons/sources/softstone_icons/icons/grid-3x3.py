"""A plain sheet in nine cells. The cuts move when filled: equal as white first, then equal as solids.
The corners are smaller than FIRM, so the outer cells stay cells."""
from softstone_icons.parts import *

LUCIDE = 'grid-3x3'
CATEGORY = 'layout'
TAGS = 'table, cells, matrix, tiles'
STATUS = 'approved'


def draw():
    lines = []
    for at, solid in ((8.83, 8.17), (15.17, 15.83)):
        lines += [line((at, 2.5), (at, 21.5), filled=((solid, 2.5), (solid, 21.5))),
                  line((2.5, at), (21.5, at), filled=((2.5, solid), (21.5, solid)))]
    return Icon(body(box(1.5, 1.5, 22.5, 22.5, 3, 3, 4.1, 3)), lines)
