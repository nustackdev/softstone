"""The f and the i of softstone display, joined: the bar of the f runs on into the stem of the i."""
from softstone_icons.parts import *

LUCIDE = 'ligature'
CATEGORY = 'writing'
TAGS = 'fi, joined letters, typography, font feature'
STATUS = 'approved'


def draw():
    return Icon(
        line((7.6, 21), (7.6, 3, 5), (17.4, 3)), line((3.4, 10.2), (17, 10.2, .8), (17, 21)),
        sign=True,
    )
