"""A screen with the letters H and D."""
from softstone_icons.parts import *

LUCIDE = 'hd'
CATEGORY = 'media'
TAGS = 'high definition, resolution, video, quality'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)),
        line((6.2, 8), (6.2, 16)), line((10.3, 8), (10.3, 16)), line((6.2, 12), (10.3, 12)),
        line(*box(14, 9, 18, 15, .3, 3.4, 3.4, .3), closed=True),
    )
