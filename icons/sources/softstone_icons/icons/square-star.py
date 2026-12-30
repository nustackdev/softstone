"""A small star in a plain sheet. It is solid: an outlined one has no room for its white."""
from softstone_icons.parts import *

LUCIDE = 'square-star'
CATEGORY = 'status'
TAGS = 'favourite, rating, best, featured'
STATUS = 'approved'


def ray(k, far):
    """a point far from the middle; the first one stands upright, ten go around"""
    a = math.radians(36 * k - 90)
    return 12 + far * math.cos(a), 12.5 + far * math.sin(a)


def draw():
    star = dot(12, 12)
    star.points = [(*ray(k, 3.2 if k % 2 else 6.4), .75) for k in range(10)]
    for k in range(8, -1, -2):
        star.points = blunt(star.points, k, 1, .45)
    return Icon(square(), star)
