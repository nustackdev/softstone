"""A board that points to the right, on its post."""
from nuglyph.parts import *

LUCIDE = 'signpost'
CATEGORY = 'things'
TAGS = 'direction, guide, way, navigation'
STATUS = 'draft'


def draw():
    return Icon(
        line((10.5, 1.2), (10.5, 5.4), ink=True),
        line((10.5, 14.4), (10.5, 22.8), ink=True),
        body([(1.5, 4.4, FIRM), (17, 4.4, 2.6), (23.6, 10, 2.4), (17, 15.6, 2.6), (1.5, 15.6, FIRM)]),
    )
