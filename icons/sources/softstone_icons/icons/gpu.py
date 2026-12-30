"""A card on its bracket, with two fans and the connector below. When filled a fan is a white ring with a dark hub."""
from softstone_icons.parts import *

LUCIDE = 'gpu'
CATEGORY = 'code'
TAGS = 'graphics card, video card, hardware, compute'
STATUS = 'approved'


def draw():
    card = box(1.5, 3.5, 22.5, 16.7, 1, 3.4, 3.4, 1)
    return Icon(
        body(box(6.5, 13, 15.5, 21.5, 0, 0, 2, 2)), clear(card), body(card),
        line((2.5, 1.3), (2.5, 22.5), ink=True),
        [line(*round_form(x, 10.1, 2), closed=True, filled=round_form(s, 10.1, 2.2))
         for x, s in ((8, 7.7), (16, 16.3))],
    )
