"""A kidney bean with the mark where it hung in its pod."""
from softstone_icons.parts import *

LUCIDE = 'bean'
CATEGORY = 'things'
TAGS = 'legume, food, kidney, coffee, soy'
STATUS = 'approved'


def bean():
    """lying, with its mark above. It is laid to the upper right"""
    return mirror([(.9, 19.8, (11.1, 8.6)), (1.2, 4.6, (6.4, 5.4)), (12, 8.4, 5)])


def draw():
    mark = [(8.4, 12), (12, 13.6, 3.2), (15.6, 12)]
    return Icon(body(turn(bean(), -45)), line(*turn(mark, -45), ink=False))
