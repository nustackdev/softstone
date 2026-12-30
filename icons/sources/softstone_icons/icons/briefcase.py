"""A case with a handle and two straps. When filled they stop before the edge, cut open below it is a pair of shorts."""
from softstone_icons.parts import *

LUCIDE = 'briefcase'
CATEGORY = 'life'
TAGS = 'work, job, business, bag'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 6, 22.5, 21, FIRM, FIRM, 5, 5)),
        line((8, 6.6), (8, 2.6, 2.6), (16, 2.6, 2.6), (16, 6.6), ink=True),
        line((8, 6), (8, 21), hinge=(2.4, 2.4)),
        line((16, 6), (16, 21), hinge=(2.4, 2.4)),
    )
