"""Three scoops, one on top of two, in a bowl on a foot."""
from softstone_icons.parts import *

LUCIDE = 'ice-cream-bowl'
CATEGORY = 'life'
TAGS = 'dessert, sundae, sweet, gelato, scoop'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(12, 6, 4.8)), clear(box(8, 8, 16, 14, 0)),
        over(body(round_form(6.8, 10, 4)), body(round_form(17.2, 10, 4))),
        over(body(mirror([(4.6, 18.8, (6.4, 5)), (1.8, 12, 1.2)]))),
        line((12, 17.8), (12, 21.8), ink=True),
        line((7, 21.8), (17, 21.8)),
    )
