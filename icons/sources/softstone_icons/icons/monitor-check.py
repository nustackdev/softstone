"""The board of monitor with a check."""
from softstone_icons.parts import *

LUCIDE = 'monitor-check'
CATEGORY = 'media'
TAGS = 'screen, desktop, ready, done, connected'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), check_mark(12, 10.1, 3.8),
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
