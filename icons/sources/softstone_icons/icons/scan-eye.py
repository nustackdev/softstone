"""The corners of scan around a small eye. Its pupil is a dot: a ring has no room."""
from softstone_icons.parts import *

LUCIDE = 'scan-eye'
CATEGORY = 'layout'
TAGS = 'iris, look, detect, vision, recognise'
STATUS = 'approved'


def draw():
    lid = [(3.3, 12, 2), (8.4, 6.4, (4.9, 3.6)), (15.6, 6.4, (3.6, 4.9)),
           (20.7, 12, 2), (15.6, 17.6, (4.9, 3.6)), (8.4, 17.6, (3.6, 4.9))]
    return Icon(corners(3, 4, 3.4), body(lid), dot(12, 12, 1.5), sign=True)
