"""The board of monitor with the arrow of folder-up."""
from softstone_icons.parts import *

LUCIDE = 'monitor-up'
CATEGORY = 'media'
TAGS = 'screen, desktop, upload, share, cast'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), arrow(270, y=10.5, long=6.6, wing=4.4, bend=1.2),
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
