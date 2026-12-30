"""A cross with four broad arms, all corners alike."""
from softstone_icons.parts import *

LUCIDE = 'cross'
CATEGORY = 'things'
TAGS = 'medical, health, first aid, hospital, plus'
STATUS = 'approved'


def draw():
    arm = [(8, 8, .9), (8, 1.5, 2.2), (16, 1.5, 2.2)]
    return Icon(body([p for k in range(4) for p in turn(arm, 90 * k)]))
