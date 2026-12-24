"""A can in three layers."""
from nuglyph.parts import *

LUCIDE = 'database'
CATEGORY = 'code'
TAGS = 'data, storage, server, table'
STATUS = 'draft'


def draw():
    return Icon(
        body(box(3, 1.5, 21, 22.5, (5, 6), (6, 5), (5, 6), (6, 5))),
        line((3, 8.6), (21, 8.6)),
        line((3, 15.4), (21, 15.4)),
    )
