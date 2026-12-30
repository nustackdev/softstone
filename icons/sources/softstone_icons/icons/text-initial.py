"""A large A at the head of a text: two short rows beside it, a full one below."""
from softstone_icons.parts import *

LUCIDE = 'text-initial'
CATEGORY = 'writing'
TAGS = 'drop cap, first letter, paragraph, typography'
STATUS = 'approved'


def draw():
    parts = [
        line((3.2, 14.1), (4.9, 5, 1.4), (8.5, 5, 1.4), (10.2, 14.1)), line((4.1, 10.2), (9.3, 10.2)),
        clear(box(0, 13, 13, 16, 0)),
        line((14.4, 5), (21.5, 5)), line((14.4, 12), (21.5, 12)), line((2.5, 19), (21.5, 19)),
    ]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
