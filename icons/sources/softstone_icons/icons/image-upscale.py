"""A small picture, an arrow out of it, and two corners of the large one it becomes."""
from softstone_icons.parts import *

LUCIDE = 'image-upscale'
CATEGORY = 'media'
TAGS = 'picture, photo, enlarge, resolution, enhance, resize'
STATUS = 'approved'


def draw():
    out = [line((15.6, 8.4), (21.1, 2.9)), line((15, 2.5), (21.5, 2.5, 2.4), (21.5, 9))]
    return Icon(
        body(box(1.5, 10.5, 13.5, 22.5, 2.4)), line((6, 21.5), (9.2, 16.2, 1.2), (12.5, 17.8)),
        line((2.5, 7.5), (2.5, 2.5, 4), (10, 2.5)), line((21.5, 13.5), (21.5, 21.5, 5), (16.5, 21.5)), out,
    )
