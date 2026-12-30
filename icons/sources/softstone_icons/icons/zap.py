"""A bolt, the same from above and from below."""
from softstone_icons.parts import *

LUCIDE = 'zap'
CATEGORY = 'things'
TAGS = 'fast, lightning, power, energy'
STATUS = 'approved'


def draw():
    half = [(14.2, -1, 1), (14.1, 9.4, 1), (23.6, 9.4, 3)]
    shape = half + turn(half, 180)
    white = grow(shape, -LINE)
    for k in (5, 3, 2, 0):
        shape = blunt(shape, k, 2.5, 2.2)
    return Icon(body(shape, white=white))
