"""The sheet of image-plus, open at the upper right for an arrow up."""
from softstone_icons.parts import *

LUCIDE = 'image-up'
CATEGORY = 'media'
TAGS = 'picture, photo, upload, import, send'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        square((4.1, 6.5)), dot(7.2, 8.6, 1.9), line((9, 21.5), (14.8, 14, 1.8), (21.5, 15.9)),
        clear(box(12.8, -3, 27, 11.1, 0, 0, 0, 3.4)),
        [line(*p.points, ink=True, heavy=2.4) for p in arrow(270, 18.7, 5.6, 7.6, 3.3, 1.5)],
    )
