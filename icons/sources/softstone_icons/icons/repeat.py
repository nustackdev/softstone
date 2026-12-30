"""Two arrows that follow each other round a loop. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'repeat'
CATEGORY = 'arrows'
TAGS = 'loop, again, cycle, play again'
STATUS = 'approved'


def draw():
    half = [line((2.8, 11), (2.8, 6, 4.4), (20.4, 6), heavy=2.4), line((17, 2), (21, 6, 2.4), (17, 10), heavy=2.4)]
    other = [line(*turn(p.points, 180), **p.more) for p in half]
    return Icon(half, other, sign=True)
