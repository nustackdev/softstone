"""A sheet whose lower right corner is an arrow that leaves it: `square-arrow-out-up-left` turned, so its big bend is
upper left. Lower right the arrow has taken it."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-out-down-right'
CATEGORY = 'status'
TAGS = 'open, external, resize, leave'
STATUS = 'approved'


def draw():
    arrow_out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in arrow_out:      # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=turn(move(part.points, -.4, .4), 90))
        part.points = turn(part.points, 90)
    sheet = body(box(1.5, 1.5, 22.5, 22.5, BIG, FIRM, FIRM, FIRM))
    return Icon(sheet, clear(box(10.2, 10.2, 24, 24, 3, 0, 0, 0)), arrow_out)
