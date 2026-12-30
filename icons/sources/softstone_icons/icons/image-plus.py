"""The sheet of image, open at the upper right for a plus: in the lower corner it would take the hill away.
The big bend is short on the right side: the hill needs a straight edge to end on."""
from softstone_icons.parts import *

LUCIDE = 'image-plus'
CATEGORY = 'media'
TAGS = 'add picture, upload, new photo'
STATUS = 'approved'


def draw():
    return Icon(
        square((4.1, 6.5)), dot(7.2, 8.6, 1.9), line((9, 21.5), (14.8, 14, 1.8), (21.5, 15.9)),
        clear(box(12.8, -3, 27, 11.1, 0, 0, 0, 3.4)),
        [line(*p.points, ink=True, heavy=2.4) for p in plus_mark(18.5, 5.5, 4)],
    )
