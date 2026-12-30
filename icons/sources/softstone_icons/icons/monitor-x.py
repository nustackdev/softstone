"""The board of monitor with an x."""
from softstone_icons.parts import *

LUCIDE = 'monitor-x'
CATEGORY = 'media'
TAGS = 'screen, desktop, error, disconnected, close'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), x_mark(12, 10.25, 3),
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
