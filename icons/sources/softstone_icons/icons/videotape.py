"""A video tape: its label edge above, two reels on one tape below."""
from softstone_icons.parts import *

LUCIDE = 'videotape'
CATEGORY = 'media'
TAGS = 'vhs, movie, recording, retro, film'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)), line((1.5, 8), (22.5, 8)),
        [line(*round_form(x, 14, 2.1), closed=True, filled=round_form(to, 14, 2.1))
         for x, to in ((8.1, 7.9), (15.9, 16.1))],
        line((8.1, 11.9), (15.9, 11.9)),
    )
