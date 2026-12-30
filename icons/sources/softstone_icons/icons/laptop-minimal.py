"""A flat screen and the line of its base."""
from softstone_icons.parts import *

LUCIDE = 'laptop-minimal'
CATEGORY = 'media'
TAGS = 'computer, notebook, device'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 3, 21, 16.5, FIRM)),
        line((1.5, 20.5), (22.5, 20.5), heavy=2.4, filled=((1.5, 20.3), (22.5, 20.3))),
    )
