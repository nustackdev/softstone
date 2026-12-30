"""A hand that points up: a thumb, one long finger and two folded ones. The white inside is drawn by hand, so the thumb
stays open."""
from softstone_icons.parts import *

LUCIDE = 'pointer'
CATEGORY = 'layout'
TAGS = 'hand, cursor, click, link'
STATUS = 'approved'


def draw():
    shape = [
        (7, 1.2, 2.4), (12.5, 1.2, 2.4), (12.5, 7.4, .6), (18.3, 7.4, (1.8, .95)), (18.3, 8.8, .4), (22.5, 8.8, 2.4),
        (22.5, 22.8, 7), (7.9, 22.8, 3.6), (1.1, 16, 1.8), (5.06, 12.06, 1.6), (7, 14, .6)]
    white = [       # in the long finger one whole pixel at 16, from 9 to 10.5
        (9, 3.2, .7), (10.5, 3.2, .7), (10.5, 9.4, .3), (17.3, 9.4, .3), (17.3, 10.8, .3), (20.5, 10.8, .7),
        (20.5, 20.8, 5), (8.7, 20.8, 2.6), (3.9, 16, .7), (5, 14.9, .7), (7.55, 17.4, .7), (9, 16, .7)]
    cuts = [line((x, y), (x, 12.2), filled=((moved, y), (moved, 12.2)), heavy=1.6)
            for x, y, moved in ((11.5, 7.4, 13.3), (17.3, 8.4, 18.3))]
    return Icon(body(shape, white=white), cuts)
