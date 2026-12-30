"""The frame of `message-square` in dashes, laid out as in square-dashed: whole corners, a whole tail and a dash between
them. Its corners are smaller than FIRM: every piece ends straight."""
from softstone_icons.parts import *

LUCIDE = 'message-square-dashed'
CATEGORY = 'people'
TAGS = 'draft, pending, empty comment, placeholder'
STATUS = 'approved'


def draw():
    frame = grow([(1.5, 1.5, 3.2), (22.5, 1.5, 3.2), (22.5, 19.2, 3.2), (6.8, 19.2, 1.6), (1.5, 23.4, .3)], -LINE / 2)
    gaps = [(6, 0, 9, 5), (15, 0, 18, 5), (18, 5.8, 24, 8.3), (18, 12.4, 24, 14.9),
            (15.3, 15, 18, 21), (8.4, 15, 11.1, 21), (0, 5.8, 5, 8.3), (0, 12.4, 5, 14.9)]
    return Icon(line(*frame, closed=True), [clear(box(*gap, 0)) for gap in gaps], sign=True)
