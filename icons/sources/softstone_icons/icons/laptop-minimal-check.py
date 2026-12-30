"""The screen of laptop-minimal with a check."""
from softstone_icons.parts import *

LUCIDE = 'laptop-minimal-check'
CATEGORY = 'media'
TAGS = 'computer, notebook, done, ready, device'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 3, 21, 16.5, FIRM)), check_mark(12, 9.55, 3.3),
        line((1.5, 20.5), (22.5, 20.5), heavy=2.4, filled=((1.5, 20.3), (22.5, 20.3))),
    )
