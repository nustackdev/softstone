"""A cassette: two reels on one tape, and its foot."""
from softstone_icons.parts import *

LUCIDE = 'cassette-tape'
CATEGORY = 'media'
TAGS = 'music, audio, recording, retro, tape'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)),
        [line(*round_form(x, 9.7, 2.1), closed=True, filled=round_form(to, 9.7, 2.1))
         for x, to in ((8.1, 7.9), (15.9, 16.1))],
        line((8.1, 11.8), (15.9, 11.8)),
        line((7.9, 20), (8.7, 15.5, 1), (15.3, 15.5, 1), (16.1, 20)),
    )
