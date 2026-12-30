"""A folded crane: neck, wing and tail stand up from its body."""
from softstone_icons.parts import *

LUCIDE = 'origami'
CATEGORY = 'things'
TAGS = 'paper, fold, crane, bird, art'
STATUS = 'approved'
ALLOWED = {'thick': 'neck and tail run into the fold between wing and body', 'white': 'the wing is narrow in its point'}


def draw():
    return Icon(
        line((2, 10), (5.4, 5, .9), (9.6, 16.6), ink=True, heavy=2.3),
        line((21.8, 4.6), (17.8, 17), ink=True, heavy=2.3),
        body([(7.2, 14, 1), (20, 14.4, 2), (18.8, 19.8, 2), (13, 23.4, 2.6)]),
        body([(13, 0, 2.6), (18.6, 14.8, 1.6), (7.6, 15.6, 1.6)]),
        seam((8.4, 16.5), (18.6, 15.7)),
    )
