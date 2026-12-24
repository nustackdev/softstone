"""Three rows that make room for a play sign. A sign, so the rows are as heavy as those of the other lists."""
from nuglyph.parts import *

LUCIDE = 'list-video'
CATEGORY = 'signs'
TAGS = 'playlist, queue, watch later'
STATUS = 'approved'


def draw():
    rows = [line((2.5, y), (x, y)) for y, x in ((4, 21.5), (12, 9.5), (20, 9.5))]
    return Icon(rows, body([(13, 8.2, 3.8), (23.4, 15.4, 3.6), (13, 22.6, 3.8)]), sign=True)
