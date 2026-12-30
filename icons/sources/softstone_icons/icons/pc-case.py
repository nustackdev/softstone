"""A tall case with two drives and its button."""
from softstone_icons.parts import *

LUCIDE = 'pc-case'
CATEGORY = 'code'
TAGS = 'tower, computer, desktop, hardware'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.5, 1.3, 19.5, 22.7, 3.4)), line((8.4, 6.5), (15.6, 6.5)), line((8.4, 11), (15.6, 11)),
        dot(14.4, 17.2, 1.5),
    )
