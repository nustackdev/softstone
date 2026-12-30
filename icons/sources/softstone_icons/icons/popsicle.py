"""An ice on its stick, round above, with two grooves."""
from softstone_icons.parts import *

LUCIDE = 'popsicle'
CATEGORY = 'life'
TAGS = 'ice cream, ice lolly, summer, dessert, sweet'
STATUS = 'approved'


def draw():
    def laid(points):
        return turn(points, -45, 12, 12)
    return Icon(
        body(laid(box(5.5, .35, 18.5, 17.6, (6.4, 7), (7, 6.4), 2.4, 2.4))),
        line(*laid([(10, 6), (10, 13)])), line(*laid([(14, 6), (14, 13)])),
        line(*laid([(12, 16), (12, 26)]), ink=True),
    )
