"""The sheet of image, and the edge of one behind it.
The big bend is smaller here: the hill needs a straight edge to end on."""
from softstone_icons.parts import *

LUCIDE = 'images'
CATEGORY = 'media'
TAGS = 'pictures, photos, gallery, album'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5.5, 1.5, 22.5, 18.5, FIRM, FIRM, 5.4, FIRM)),
        dot(10.9, 6.8, 1.7),
        line((11.8, 17.5), (17.2, 8.7, 1.6), (21.5, 10.4)),
        line((2.5, 7), (2.5, 21.5, 5.6), (17, 21.5)),
    )
