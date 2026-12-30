"""The monitor with an open corner for an arrow that leaves it.
The lower right corner is smaller than FIRM, so the short end above it stands straight."""
from softstone_icons.parts import *

LUCIDE = 'screen-share'
CATEGORY = 'media'
TAGS = 'present, share screen, broadcast, stream'
STATUS = 'approved'


def draw():
    parts = arrow(-45, 17.6, 6.4, 10.6, 5.4, 2.4)
    for part in parts:
        part.more.update(ink=True, heavy=2.4, filled=move(part.points, -.2, .2))
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM, FIRM, 3, FIRM)),
        line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)),
        clear(box(11.1, 0, 25, 12.9, 0, 0, 0, 3)), parts,
    )
