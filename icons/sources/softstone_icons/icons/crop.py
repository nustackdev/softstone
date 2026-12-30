"""Two angles that lie across each other. Their two bends are a pair."""
from softstone_icons.parts import *

LUCIDE = 'crop'
CATEGORY = 'layout'
TAGS = 'cut, trim, frame, resize picture'
STATUS = 'approved'


def draw():
    return Icon(line((6, 1), (6, 18, 4.4), (23, 18)), line((18, 23), (18, 6, 4.4), (1, 6)), sign=True)
