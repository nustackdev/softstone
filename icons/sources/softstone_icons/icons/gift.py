"""A box, its lid and a bow of two loops. When filled the ribbon parts the box, the lid stays whole."""
from softstone_icons.parts import *

LUCIDE = 'gift'
CATEGORY = 'things'
TAGS = 'present, surprise, bonus, reward'
STATUS = 'approved'
ALLOWED = {'thick': 'both loops of the bow and the ribbon meet in the knot'}


def draw():
    loop = [(4.6, 7.2, 2.4), (4.6, 2, 2.6), (10.2, 2, 3), (12, 7.2, .4)]
    return Icon(
        body(box(2.8, 10.4, 21.2, 22.7, .3, .3, 5, 5)),
        body(box(1, 6.2, 23, 12.4, 2, 2, 1.6, 1.6)),
        seam((2.8, 13.4), (21.2, 13.4)),
        line((12, 11.4), (12, 22.7), filled=((12, 13.4), (12, 22.7))),
        line(*loop, closed=True, ink=True), line(*mirror(loop)[3:], closed=True, ink=True),
    )
