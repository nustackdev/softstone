"""A plain sheet whose upper left corner is an arrow that leaves it: `square-arrow-out-up-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-out-up-left'
CATEGORY = 'status'
TAGS = 'open, external, back, leave'
STATUS = 'approved'


def draw():
    arrow_out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in arrow_out:      # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=turn(move(part.points, -.4, .4), 270))
        part.points = turn(part.points, 270)
    sheet = square()
    return Icon(sheet, clear(box(0, 0, 13.8, 13.8, 0, 0, 3, 0)), arrow_out)
