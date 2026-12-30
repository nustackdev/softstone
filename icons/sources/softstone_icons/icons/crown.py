"""Three points, the middle one highest, and a band below."""
from softstone_icons.parts import *

LUCIDE = 'crown'
CATEGORY = 'things'
TAGS = 'king, premium, best, vip'
STATUS = 'approved'


def draw():
    shape = [(2.9, 17.4, 2.4), (.5, 2.2, 0), (7.4, 8.2, 1.4), (12, -.4, 0), (16.6, 8.2, 1.4), (23.5, 2.2, 0),
             (21.1, 17.4, 2.4)]
    white = grow(shape, -LINE)
    for k in (5, 3, 1):
        shape = blunt(shape, k, 2.4, 1.6)
    return Icon(
        body(shape, white=white),
        line((4, 21.6), (20, 21.6), filled=((4, 21.2), (20, 21.2)), heavy=2.8),
    )
