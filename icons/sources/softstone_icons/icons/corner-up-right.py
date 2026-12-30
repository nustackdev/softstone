"""A line that rises, bends and ends in an arrow to the right."""
from softstone_icons.parts import *

LUCIDE = 'corner-up-right'
CATEGORY = 'arrows'
TAGS = 'forward, turn, redirect, branch off'
STATUS = 'approved'


def draw():
    return Icon(line((4, 20.5), (4, 9, 6), (20, 9)), line((14.6, 3), (20.6, 9, 2.4), (14.6, 15)), sign=True)
