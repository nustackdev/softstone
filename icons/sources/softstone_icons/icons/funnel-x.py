"""The funnel, a little to the left, and an x beside its spout."""
from softstone_icons.parts import *

LUCIDE = 'funnel-x'
CATEGORY = 'signs'
TAGS = 'clear filter, remove filter, reset'
STATUS = 'approved'


def funnel(x=12, half=10.5, foot=22.5):
    """a rim, two slopes and a spout around x. The rim corner is two bends outside and one point inside"""
    neck, rim, slope = 13.2, 4.2, (half - 3) / 9
    wide = half + (rim - 1.5) * slope       # where the slope would meet the top edge
    left = [(x - 3, foot, 1.3), (x - 3, neck, 1.8)]
    return body(mirror([*left, (x - half, rim, 1), (x - half, 1.5, 1.7)], x),
                white=grow(mirror([*left, (x - wide, 1.5, 0)], x), -LINE))


def draw():
    return Icon(funnel(11, 10), [line(*part.points, heavy=2.4) for part in x_mark(19.2, 18.8, 2.7)])
