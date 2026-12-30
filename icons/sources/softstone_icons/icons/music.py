"""Two notes on one beam. The heads are wider than high, so they are notes and not dots."""
from softstone_icons.parts import *

LUCIDE = 'music'
CATEGORY = 'media'
TAGS = 'song, note, audio, sound'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(5.6, 18.6, 4.2, 3.6)), body(round_form(17.4, 16.2, 4.2, 3.6)),
        line((8.8, 19.2), (8.8, 5, 1.2), (20.6, 2.6, 1.2), (20.6, 16.8), ink=True),
    )
