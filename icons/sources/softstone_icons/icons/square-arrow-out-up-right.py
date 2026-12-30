"""A plain sheet whose upper right corner is an arrow that leaves it. When filled the corner is clear around it."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-out-up-right'
CATEGORY = 'status'
TAGS = 'open, external, new window, leave'
STATUS = 'approved'


def draw():
    arrow_out = [line((13, 11), (21.1, 2.9)), line((13.7, 2.5), (21.5, 2.5, 2.4), (21.5, 10.3))]
    for part in arrow_out:      # it grows inwards
        part.more.update(ink=True, heavy=2.8, filled=move(part.points, -.4, .4))
    return Icon(square(), clear(box(10.2, 0, 24, 13.8, 0, 0, 0, 3)), arrow_out)
