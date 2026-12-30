"""The loop of repeat round the 1 of our typeface. The loop is a little higher here and its heads smaller, so the 1 has
room. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'repeat-1'
CATEGORY = 'arrows'
TAGS = 'loop one, single, again, play one again'
STATUS = 'approved'


def draw():
    half = [line((2.8, 11), (2.8, 5.6, 4.4), (20.4, 5.6), heavy=2.4),
            line((17.2, 1.8), (21, 5.6, 2.4), (17.2, 9.4), heavy=2.4)]
    other = [line(*turn(p.points, 180), **p.more) for p in half]
    one = [line((12.75, 8.3), (12.75, 15.7), heavy=2.4), line((9.8, 10.5), (12.6, 9.3), heavy=2.4)]
    return Icon(half, other, one, sign=True)
