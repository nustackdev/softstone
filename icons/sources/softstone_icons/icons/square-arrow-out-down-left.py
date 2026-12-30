"""A plain sheet whose lower left corner is an arrow that leaves it: `square-arrow-out-up-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-out-down-left'
CATEGORY = 'status'
TAGS = 'open, external, bring in, leave'
STATUS = 'approved'


def draw():
    arrow_out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in arrow_out:      # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=turn(move(part.points, -.4, .4), 180))
        part.points = turn(part.points, 180)
    sheet = square()
    return Icon(sheet, clear(box(0, 10.2, 13.8, 24, 0, 3, 0, 0)), arrow_out)
