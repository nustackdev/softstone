"""The sheet of tag, smaller, and the edge of one behind it."""
from softstone_icons.parts import *

LUCIDE = 'tags'
CATEGORY = 'things'
TAGS = 'labels, prices, categories, versions'
STATUS = 'approved'


def draw():
    k = .82
    sheet = [(1.5, 1.5, FIRM), (12.2, 1.5, 2), (23.9, 13.2, 4), (13.2, 23.9, 4), (1.5, 12.2, 2)]
    return Icon(
        body([(5.5 + (x - 1.5) * k, 1.2 + (y - 1.5) * k, bend * k) for x, y, bend in sheet]),
        dot(10.5, 6.2, 1.4),
        line((2.5, 6.2), (2.5, 11.2, 2), (13.3, 22)),
    )
