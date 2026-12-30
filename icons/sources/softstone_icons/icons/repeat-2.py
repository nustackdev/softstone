"""Two arrows that follow each other, one up and one down. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'repeat-2'
CATEGORY = 'arrows'
TAGS = 'loop, again, cycle, retweet, repost'
STATUS = 'approved'


def draw():
    half = [line((5.8, 5), (5.8, 18.8, 4.6), (12.8, 18.8), heavy=2.4),
            line((2, 8.2), (5.8, 4.4, 2.4), (9.6, 8.2), heavy=2.4)]
    other = [line(*turn(p.points, 180), **p.more) for p in half]
    return Icon(half, other, sign=True)
