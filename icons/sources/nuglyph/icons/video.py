"""A camera with its lens to the right."""
from nuglyph.parts import *

LUCIDE = 'video'
CATEGORY = 'media'
TAGS = 'film, record, call, meeting'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 15.5, 19.5, FIRM, FIRM, 5, 5)),
        body([(13.5, 10.4, .3), (22.5, 5, 2.4), (22.5, 19, 2.4), (13.5, 13.6, .3)]),
    )
