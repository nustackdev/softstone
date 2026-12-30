"""A folder, and the small clock of `calendar-clock` over its lower left corner. The clock stays a ring when filled."""
from softstone_icons.parts import *

LUCIDE = 'folder-clock'
CATEGORY = 'files'
TAGS = 'recent folder, history, scheduled, later'
STATUS = 'approved'


def draw():
    x, y = 7.2, 16.8
    return Icon(
        folder(seams=False), clear(box(-1, 9, 15, 27, 0)), line(*round_form(x, y, 5.1), closed=True, ink=True),
        line((x - .3, y - 2.5), (x - .3, y + .6, .9), (x + 2.1, y + 1.8), ink=True),
    )
