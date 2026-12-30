"""The board of clipboard with two rows, a dot and a line each."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-list'
CATEGORY = 'files'
TAGS = 'tasks, to do, form, checklist'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
        [(dot(7.9, y, 1.25), line((11.4, y), (16.8, y))) for y in (12.3, 16.9)],
    )
