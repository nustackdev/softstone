"""A text cursor, split at both ends, that stands in a field."""
from softstone_icons.parts import *

LUCIDE = 'text-cursor-input'
CATEGORY = 'writing'
TAGS = 'text field, caret, rename, form'
STATUS = 'approved'


def draw():
    side = [(4.8, 2.4), (6.9, 2.4, 1.4), (8.6, 4.1, 1.2), (8.6, 19.9, 1.2), (6.9, 21.6, 1.4), (4.8, 21.6)]
    return Icon(
        body(box(1.5, 6, 22.5, 18, 2, 2, 4, 2)),
        clear(box(4.9, 4, 12.3, 20, 0)),
        line(*side, ink=True, heavy=2.4), line(*[(17.2 - x, y, *b) for x, y, *b in side], ink=True, heavy=2.4),
    )
