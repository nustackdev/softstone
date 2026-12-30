"""Three arrows that follow each other round a triangle. Each one bends at a corner."""
from softstone_icons.parts import *

LUCIDE = 'recycle'
CATEGORY = 'things'
TAGS = 'reuse, green, sustainable, waste, environment'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both lines of the head meet in one corner'}


X, Y, R = 12, 13.1, 10.5


def draw():
    top, down = Y - R, math.sqrt(3) / 2
    tip = X + .5 * 10.5, top + down * 10.5
    arrow_ = [
        [(X - .5 * 5.2, top + down * 5.2), (X, top, 4.6), (tip[0] - .2, tip[1] - .3)],
        turn([(tip[0] - 4, tip[1] - 4), (*tip, .9), (tip[0] - 4, tip[1] + 4)], 60, *tip),
    ]
    return Icon([line(*turn(p, 120 * k, X, Y), heavy=2.4) for k in range(3) for p in arrow_], sign=True)
