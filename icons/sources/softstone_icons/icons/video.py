"""A camera with its lens to the right.
The two right corners are smaller than FIRM: the lens joins a straight side."""
from softstone_icons.parts import *

LUCIDE = 'video'
CATEGORY = 'media'
TAGS = 'film, record, call, meeting'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 15.5, 19.5, FIRM, 3.4, 3.8, 5)),
        body([(13.5, 10.6, .3), (22.5, 5, 2.4), (22.5, 19, 2.4), (13.5, 13.4, .3)]),
    )
