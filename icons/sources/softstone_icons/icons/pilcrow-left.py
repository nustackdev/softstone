"""The sign of `pilcrow`, and below it a long arrow to the left."""
from softstone_icons.parts import *

LUCIDE = 'pilcrow-left'
CATEGORY = 'writing'
TAGS = 'text direction, right to left, rtl, paragraph'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    a, b, c, d, e, f = 6.8, 13.9, 12.9, 18, 12.7, 21
    sign = arrow(180, x=12, y=18.2, long=20.4, wing=3.9, bend=1.3)
    for part in sign:
        part.more['heavy'] = 2.4
    return Icon(
        body([(a, 1.5, (3.8, 4)), (b, 1.5, 0), (b, 9.7, 0), (a, 9.7, (4, 3.8))]),
        line((c, 2.5), (c, 13.6), ink=True, heavy=2.4), line((d, 2.5), (d, 13.6), ink=True, heavy=2.4),
        line((e, 2.5), (f, 2.5), ink=True), sign,
    )
