"""A page, and the shut lock of folder-lock over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-lock'
CATEGORY = 'files'
TAGS = 'private document, secure, protected'
STATUS = 'approved'


def draw():
    return Icon(
        page(), clear(box(-1, 10.8, 12.5, 27, 0, 6, 0, 0)),
        body(box(1.4, 16.4, 10.6, 22.7, 1.6, 1.6, 2.4, 2.4)),
        line((3.7, 16.9), (3.7, 13.3, (2.4, 2.2)), (8.3, 13.3, (2.2, 2.4)), (8.3, 16.9), ink=True),
    )
