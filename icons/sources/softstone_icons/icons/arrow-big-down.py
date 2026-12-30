"""A broad arrow down. One body, its tip as soft as our triangles."""
from softstone_icons.parts import *

LUCIDE = 'arrow-big-down'
CATEGORY = 'arrows'
TAGS = 'lower, vote, drop'
STATUS = 'approved'


def draw():
    sharp = [(12, .1, 5.6), (24.9, 12.6), (15.8, 12.6, .7), (15.8, 22.2, 2),
             (8.2, 22.2, 2), (8.2, 12.6, .7), (-.9, 12.6)]
    right = [(22.2, 9.98, (3, 1)), (22.2, 12.6, (1.7, 2.2))]      # the wings end blunt, their white in one point
    left = [(1.8, 12.6, (2.2, 1.7)), (1.8, 9.98, (1, 3))]
    form = [sharp[0], *right, *sharp[2:6], *left]
    return Icon(body(turn(form, 180), white=grow(turn(sharp, 180), -LINE)))
