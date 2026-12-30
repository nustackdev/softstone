"""A bloom of rolled petals on a bent stem with one leaf."""
from softstone_icons.parts import *

LUCIDE = 'rose'
CATEGORY = 'things'
TAGS = 'flower, love, valentine, plant, romance'
STATUS = 'approved'
ALLOWED = {'white': 'the rolled petal ends narrow where it leaves the edge, and so does the leaf at the stem'}


def around(far, degrees, bend=0):
    """a point of the bloom, seen from its middle"""
    a = math.radians(degrees)
    return 14.9 + far * math.cos(a), 8.5 + far * math.sin(a), bend


def draw():
    bloom = [around(9.1, 72 * k - 45, 5.35) for k in range(5)]
    curl = [around(7.4, 200), around(4, 118, 2.6), around(4.1, 28, 2.8), around(4, -62, 2.6), around(1.2, 180)]
    return Icon(
        line((2, 22), (4, 16, 3.4), (10, 12.4), ink=True),
        body([(2.8, 19.8, .6), (12, 15.6, (6.6, 5)), (16, 22.4, 1), (6.4, 23.4, (6, 3.4))]),
        over(body(bloom)),
        line(*curl, ink=False),
    )
