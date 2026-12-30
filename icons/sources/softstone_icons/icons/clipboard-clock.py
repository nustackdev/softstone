"""The board of clipboard, and a clock over its lower left corner. Filled, the white under the clip is a little
thinner: the board has to hold together between clip and clock."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-clock'
CATEGORY = 'files'
TAGS = 'history, pending task, time sheet, later'
STATUS = 'approved'


def draw():
    x, y = 6.6, 17.4
    clip = box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)), clear(clip),
        seam((7.6, -1), (7.6, 7.6, 2.4), (16.4, 7.6, 2.4), (16.4, -1), longer=0), body(clip),
        clear(box(-1, 10.4, 13.6, 27, 0, 6, 0, 0)), line(*round_form(x, y, 4.5), closed=True, ink=True),
        line((x - .4, y - 1.95), (x - .4, y + .3, .7), (x + 1.5, y + 1), ink=True),
    )
