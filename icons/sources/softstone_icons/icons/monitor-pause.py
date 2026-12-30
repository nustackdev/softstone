"""The board of monitor with two bars."""
from softstone_icons.parts import *

LUCIDE = 'monitor-pause'
CATEGORY = 'media'
TAGS = 'screen, desktop, video, break, hold'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), [line((x, 7), (x, 13.5)) for x in (9.8, 14.2)],
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
