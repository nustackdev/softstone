"""The sheet of `notepad-text` in dashes. The edge with the rings is whole: they hold on to it."""
from softstone_icons.parts import *

LUCIDE = 'notepad-text-dashed'
CATEGORY = 'writing'
TAGS = 'draft, missing notes, placeholder, template'
STATUS = 'approved'


def draw():
    gaps = [(0, y, 24, y + 2.7) for y in (9.2, 14.9)] + [(x, 19, x + 2.7, 24) for x in (7.8, 13.5)]
    return Icon(
        line((4, 4.5, 2.6), (20, 4.5, 2.6), (20, 21.7, 2.6), (4, 21.7, 2.6), closed=True, heavy=2.4),
        [clear(box(*gap, 0)) for gap in gaps],
        [line((x, 1.6), (x, 7.4), heavy=2.2) for x in (7.9, 12, 16.1)],
        line((8, 12.2), (16, 12.2), heavy=2.4), line((8, 16.9), (12.8, 16.9), heavy=2.4),
        sign=True,
    )
