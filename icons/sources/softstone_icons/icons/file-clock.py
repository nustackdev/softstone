"""A page, and the clock of calendar-clock over its lower left corner. No fold: filled, the page would fall apart."""
from softstone_icons.parts import *

LUCIDE = 'file-clock'
CATEGORY = 'files'
TAGS = 'history, recent document, version, time'
STATUS = 'approved'


def draw():
    x, y = 7.2, 16.8
    return Icon(
        page(fold=False), clear(box(-1, 9.1, 14.9, 27, 0, 6, 0, 0)),
        line(*round_form(x, y, 5.1), closed=True, ink=True),
        line((x - .3, y - 2.5), (x - .3, y + .6, .9), (x + 2.1, y + 1.8), ink=True),
    )
