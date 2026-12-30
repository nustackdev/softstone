"""A round body with an arrow that leaves it, `circle-arrow-out-up-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'circle-arrow-out-down-left'
CATEGORY = 'status'
TAGS = 'leave, exit, move, outgoing'
STATUS = 'approved'


def draw():
    out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in out:            # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=turn(move(part.points, -.4, .4), 180))
        part.points = turn(part.points, 180)
    return Icon(circle(), clear(turn(box(10.2, 0, 24, 13.8, 0, 0, 0, 3), 180)), out)
