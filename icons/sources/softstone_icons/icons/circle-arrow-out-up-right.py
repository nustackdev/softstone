"""A round body with an arrow that leaves it, the arrow of `square-arrow-out-up-right`."""
from softstone_icons.parts import *

LUCIDE = 'circle-arrow-out-up-right'
CATEGORY = 'status'
TAGS = 'open, external, leave, outgoing'
STATUS = 'approved'


def draw():
    out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in out:            # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=move(part.points, -.4, .4))
    return Icon(circle(), clear(box(10.2, 0, 24, 13.8, 0, 0, 0, 3)), out)
