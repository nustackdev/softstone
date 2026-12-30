"""A flat screen on a wide base. When filled a white line is the hinge.
The lid is low, so its corners are smaller than FIRM."""
from softstone_icons.parts import *

LUCIDE = 'laptop'
CATEGORY = 'media'
TAGS = 'computer, device, notebook'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 3.2, 20.5, 16.7, 3.4, 3.4, .8, .8)),
        clear(box(1, 15.8, 23, 24, 0)),
        body([(3.5, 14.7, .3), (20.5, 14.7, .3), (22.9, 20.8, 2.6), (1.1, 20.8, 2.6)]),
        seam((3.5, 15.7), (20.5, 15.7)),
    )
