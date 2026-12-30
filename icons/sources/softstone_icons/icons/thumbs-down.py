"""`thumbs-up` turned over, with the cuff on the other side."""
from softstone_icons.parts import *

LUCIDE = 'thumbs-down'
CATEGORY = 'people'
TAGS = 'dislike, bad, reject, disagree, downvote'
STATUS = 'approved'


def draw():
    shape = [(1.5, 9.6, 2.4), (7, 9.6, 1.4), (11, 1.3, 1.4), (17, 1.3, 4.2), (15.6, 8.6, 1), (22.9, 8.6, 3.6),
             (20.6, 22.5, 6), (1.5, 22.5, 2.4)]
    inside = grow(shape, -LINE)
    white = [inside[0], (6.4, 11.6, .3), (7, 14.2, .3), *inside[2:]]
    return Icon(body(turn(shape, 180), white=turn(white, 180)), line((17, 14.4), (17, 1.5)))
