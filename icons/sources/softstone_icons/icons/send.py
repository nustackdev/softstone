"""A paper plane to the upper right. The fold stops short of the tip, or the white beside it gets too thin."""
from softstone_icons.parts import *

LUCIDE = 'send'
CATEGORY = 'people'
TAGS = 'paper plane, submit, message, share'
STATUS = 'approved'


def draw():
    shape = [(24, 0, 3), (14.8, 25, 3), (10.1, 13.9, 1.2), (-1, 9.2, 3)]
    white = grow(shape, -LINE)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    return Icon(body(shape, white=white), line((10.1, 13.9), (15.6, 8.4)))
