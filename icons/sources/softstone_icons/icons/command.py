"""Four loops round a small square, one line for each loop."""
from softstone_icons.parts import *

LUCIDE = 'command'
CATEGORY = 'code'
TAGS = 'cmd, key, shortcut, keyboard, mac'
STATUS = 'approved'


def draw():
    loop = [(8.4, 13.5), (8.4, 2.2, 3.1), (2.2, 2.2, 3.1), (2.2, 8.4, 3.1), (13.5, 8.4)]
    return Icon([line(*turn(loop, 90 * k), heavy=2.4) for k in range(4)], sign=True)
