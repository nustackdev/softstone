"""A record on its player, and the arm beside it."""
from softstone_icons.parts import *

LUCIDE = 'turntable'
CATEGORY = 'media'
TAGS = 'vinyl, dj, record player, music'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)), line(*round_form(9.8, 12, 3.8), closed=True), dot(9.8, 12, 1.15),
        line((17.8, 7), (17.8, 13.6, 2.6), (15.8, 17.2), filled=((18, 7), (18, 13.6, 2.6), (16.1, 17.2))),
    )
