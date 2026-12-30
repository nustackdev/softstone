"""The board of monitor over one line."""
from softstone_icons.parts import *

LUCIDE = 'tv-minimal'
CATEGORY = 'media'
TAGS = 'television, screen, display, watch'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)),
        line((7.5, 21.5), (16.5, 21.5), heavy=2.4, filled=((7.5, 21.3), (16.5, 21.3))),
    )
