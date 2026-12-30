"""A full row, and one that turns and comes back as an arrow. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'text-wrap'
CATEGORY = 'signs'
TAGS = 'line break, word wrap, wrap lines, return'
STATUS = 'approved'


def draw():
    parts = [
        line((2.5, 2.5), (21.5, 2.5)), line((2.5, 17.5), (7.9, 17.5)),
        line((2.5, 10), (20.8, 10, 3.75), (20.8, 17.5, 3.75), (12, 17.5)),
        line((15, 13.6), (11.4, 17.5, 1.9), (15, 21.4)),
    ]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
