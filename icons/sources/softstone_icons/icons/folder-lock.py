"""A folder, and a shut lock over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'folder-lock'
CATEGORY = 'files'
TAGS = 'private folder, secure, protected'
STATUS = 'approved'


def draw():
    return Icon(
        folder(seams=False), clear(box(-1, 9.1, 12.5, 27, 0, 6, 0, 0)),
        body(box(1.4, 14.7, 10.6, 21, 1.6, 1.6, 2.4, 2.4)),
        line((3.7, 15.2), (3.7, 11.6, (2.4, 2.2)), (8.3, 11.6, (2.2, 2.4)), (8.3, 15.2), ink=True),
    )
