"""Three rows that make room for a play sign. A sign, so the rows are as heavy as those of the other lists."""
from softstone_icons.parts import *

LUCIDE = 'list-video'
CATEGORY = 'signs'
TAGS = 'playlist, queue, watch later'
STATUS = 'approved'


def draw():
    return Icon([line((2.5, y), (x, y)) for y, x in ((4, 21.5), (12, 9.5), (20, 9.5))],
                body(triangle(16.36, 15.4, 14.4, 90), white=grow(triangle(16.36, 15.4, 10.94, 90), -1)), sign=True)
