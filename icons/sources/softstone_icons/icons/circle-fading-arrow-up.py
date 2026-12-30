"""The ring of `clock-fading`, which breaks up on its left side, and the arrow of `circle-arrow-up`."""
from softstone_icons.parts import *

LUCIDE = 'circle-fading-arrow-up'
CATEGORY = 'status'
TAGS = 'story, status update, upload, temporary'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    gaps = [turn([(26, 10.4), (26, 13.6), (17, 12.8), (17, 11.2)], at) for at in (50, 108, 156, 198, 240)]
    return Icon(line(*round_form(12, 12, 9.5), closed=True), [clear(gap) for gap in gaps],
                [line(*p.points, heavy=2.4) for p in arrow(270, 12, 12, 9.8, 4.4, 1.5)], sign=True)
