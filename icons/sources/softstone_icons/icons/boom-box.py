"""A long box with two speakers under its handle, and two buttons."""
from softstone_icons.parts import *

LUCIDE = 'boom-box'
CATEGORY = 'media'
TAGS = 'radio, stereo, music, audio, speakers'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 8.5, 22.5, 22, FIRM)), line((5, 9.5), (5, 2.5, 3), (19, 2.5, 3), (19, 9.5), ink=True),
        [line((x, 6), (x, 9.5), ink=True) for x in (10, 14)],
        [line(*round_form(x, 15.25, 2.1), closed=True) for x in (8.1, 15.9)],
    )
