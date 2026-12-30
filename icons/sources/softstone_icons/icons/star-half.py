"""The left half of star, open where it is cut, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'star-half'
CATEGORY = 'things'
TAGS = 'rating, half, review, favourite'
STATUS = 'approved'


def ray(k, far):
    """a point far from the middle; the first one stands upright, ten go around"""
    a = math.radians(36 * k - 90)
    return 12 + far * math.cos(a), 13 + far * math.sin(a)


def draw():
    shape = [(*ray(k, 6.6 if k % 2 else 13.3), 1.5) for k in range(10)]
    white = grow(shape, -LINE)
    for k in range(8, -1, -2):
        shape = blunt(shape, k, 2.1, .9)
    return Icon(body(shape, white=white), opening(box(12, 3.4, 13, 14, 0)), clear(box(12.8, 0, 24, 24, 0)))
