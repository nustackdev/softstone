"""The button of `timer` over an arrow that turns back round one hand."""
from softstone_icons.parts import *

LUCIDE = 'timer-reset'
CATEGORY = 'people'
TAGS = 'restart timer, stopwatch, start over'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    r, x, y = 7.8, 12.4, 13.98
    tip = x - r, y + r * (math.sqrt(2) - 1)         # on the tangent of the end of the arc, as in `turning`
    return Icon(
        line((x - 3.4, 2.2), (x + 3.4, 2.2), heavy=2.4),
        line(arc(x, y, r, 180, 495), (tip[0] + .3, tip[1] + .3), heavy=2.4),
        line((tip[0], tip[1] + 5.1), (*tip, .8), (tip[0] + 5.1, tip[1]), heavy=2.4),
        line((x, 9.2), (x, 14.8), heavy=2.4), sign=True,
    )
