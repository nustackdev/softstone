"""Three rows, and one large chevron that points to them."""
from softstone_icons.parts import *

LUCIDE = 'list-indent-increase'
CATEGORY = 'signs'
TAGS = 'nest, deeper, move right, tab'
STATUS = 'approved'


def draw():
    parts = [line((11.2, y), (22.2, y)) for y in (5, 12, 19)] + [chevron(0, 4.6, 12, 4.6, 9.2, 2)]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
