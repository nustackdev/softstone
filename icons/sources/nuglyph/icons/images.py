"""The sheet of image, and the edge of one behind it."""
from nuglyph.parts import *

LUCIDE = 'images'
CATEGORY = 'media'
TAGS = 'pictures, photos, gallery, album'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5.5, 1.5, 22.5, 18.5, FIRM, FIRM, 6, FIRM)),
        dot(10.9, 6.8, 1.7),
        line((9.8, 17.5), (16.6, 8.7, 1.6), (21.5, 11.4)),
        line((2.5, 7), (2.5, 21.5, 5.6), (17, 21.5)),
    )
