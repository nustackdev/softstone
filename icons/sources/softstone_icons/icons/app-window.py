"""A window with two buttons at the left end of its bar."""
from softstone_icons.parts import *

LUCIDE = 'app-window'
CATEGORY = 'layout'
TAGS = 'browser, program, buttons, desktop'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM, FIRM, BIG, FIRM)), line((2.5, 11), (21.5, 11)),
        [line((x + .5, 7.5), (x + 2.8, 7.5), filled=((x, 7), (x + 2.2, 7))) for x in (4.5, 9)],
    )
