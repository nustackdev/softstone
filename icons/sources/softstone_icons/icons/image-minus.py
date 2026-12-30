"""The sheet of image-plus, open at the upper right for a minus."""
from softstone_icons.parts import *

LUCIDE = 'image-minus'
CATEGORY = 'media'
TAGS = 'picture, photo, remove, delete, gallery'
STATUS = 'approved'


def draw():
    return Icon(
        square((4.1, 6.5)), dot(7.2, 8.6, 1.9), line((9, 21.5), (14.8, 14, 1.8), (21.5, 15.9)),
        clear(box(12.8, -3, 27, 11.1, 0, 0, 0, 3.4)),
        [line(*p.points, ink=True, heavy=2.4) for p in minus_mark(18.5, 5.5, 4)],
    )
