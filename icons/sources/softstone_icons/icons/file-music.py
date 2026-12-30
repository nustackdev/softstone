"""A page, and a note with its flag over the lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-music'
CATEGORY = 'files'
TAGS = 'song, note, audio, sheet music'
STATUS = 'approved'


def draw():
    return Icon(
        page(), clear(box(-1, 10.4, 12.8, 27, 0, 6, 0, 0)), body(round_form(4.7, 19.6, 3.6, 3.2)),
        line((7.3, 19.8), (7.3, 12.8, .9), (10.8, 14.4), ink=True),
    )
