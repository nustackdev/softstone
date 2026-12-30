"""Two checks, the second one half behind the first. Both are 2.4 when filled, so the arms stay apart."""
from softstone_icons.parts import *

LUCIDE = 'check-check'
CATEGORY = 'signs'
TAGS = 'all done, read, seen, delivered'
STATUS = 'approved'


def draw():
    parts = [line((1.8, 13.5), (6.3, 17.9, 2.4), (15, 6.6)), line((11.4, 15.8), (13.5, 17.9, 1.6), (22.2, 6.6))]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
