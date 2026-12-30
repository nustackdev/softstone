"""The sheet of image-plus, open at the upper right for a play mark."""
from softstone_icons.parts import *

LUCIDE = 'image-play'
CATEGORY = 'media'
TAGS = 'picture, photo, video, gif, slideshow'
STATUS = 'approved'


def draw():
    return Icon(
        square((4.1, 6.5)), dot(7.2, 8.6, 1.9), line((9, 21.5), (14.8, 14, 1.8), (21.5, 15.9)),
        clear(box(12.8, -3, 27, 11.1, 0, 0, 0, 3.4)),
        body(triangle(17.7, 5.3, 10.6, 90)),
    )
