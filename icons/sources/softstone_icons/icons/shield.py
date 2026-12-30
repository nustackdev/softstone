"""A crest: firm corners above, one long bend on each side into the point."""
from softstone_icons.parts import *

LUCIDE = 'shield'
CATEGORY = 'status'
TAGS = 'security, protection, safe, guard'
STATUS = 'approved'


def draw():
    return Icon(body(mirror([
        (12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4),
    ])))
