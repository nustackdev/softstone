"""Off: one short row is left on each side of the slash, the white runs along its lower side only."""
from softstone_icons.parts import *

LUCIDE = 'captions-off'
CATEGORY = 'media'
TAGS = 'no subtitles, cc off, text, video'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM, FIRM, .3, FIRM)), clear([(0, 0), (24, 24), (22.1, 25.9), (-1.9, 1.9)]),
        line((15.4, 11), (18.6, 11)), line((5.5, 15.5), (8.7, 15.5)), clear(box(20, 20.6, 24, 24, 0)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
