"""A fist with a raised thumb, and its cuff. The white is drawn by hand, so it runs from the cuff into the thumb."""
from softstone_icons.parts import *

LUCIDE = 'thumbs-up'
CATEGORY = 'people'
TAGS = 'like, good, approve, vote, agree'
STATUS = 'approved'


def draw():
    shape = [(1.5, 9.6, 2.4), (7, 9.6, 1.4), (11, 1.3, 1.4), (17, 1.3, 4.2), (15.6, 8.6, 1), (22.9, 8.6, 3.6),
             (20.6, 22.5, 6), (1.5, 22.5, 2.4)]
    inside = grow(shape, -LINE)
    white = [inside[0], (6.4, 11.6, .3), (7, 14.2, .3), *inside[2:]]
    return Icon(body(shape, white=white), line((7, 9.6), (7, 22.5)))
