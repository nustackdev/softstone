"""A page in front, and the edge of one behind it."""
from softstone_icons.parts import *

LUCIDE = 'files'
CATEGORY = 'files'
TAGS = 'documents, pages, copy, several'
STATUS = 'approved'


def draw():
    return Icon(
        body([(6.5, 1.3, FIRM), (14.9, 1.3, 1.4), (21.5, 7.9, 1.4), (21.5, 18.7, 6), (6.5, 18.7, FIRM)]),
        line((13.9, 1.3), (13.9, 8.9, 1.8), (21.5, 8.9), hinge=(0, 2)),
        line((3.5, 7), (3.5, 21.7, 5.6), (16, 21.7)),
    )
