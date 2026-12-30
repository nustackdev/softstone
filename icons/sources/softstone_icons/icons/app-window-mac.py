"""The window of app-window without its bar, and three round buttons."""
from softstone_icons.parts import *

LUCIDE = 'app-window-mac'
CATEGORY = 'layout'
TAGS = 'browser, program, desktop, traffic lights'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 3, 22.5, 21, FIRM, FIRM, BIG, FIRM)), [dot(x, 8) for x in (6.5, 11, 15.5)])
