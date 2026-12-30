"""Three rows, and one large chevron that points away from them."""
from softstone_icons.parts import *

LUCIDE = 'list-indent-decrease'
CATEGORY = 'signs'
TAGS = 'outdent, unnest, move left, back'
STATUS = 'approved'


def draw():
    parts = [line((11.2, y), (22.2, y)) for y in (5, 12, 19)] + [chevron(180, 4.6, 12, 4.6, 9.2, 2)]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
