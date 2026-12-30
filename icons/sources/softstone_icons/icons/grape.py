"""Six true round grapes in rows of three, two and one, under a short twig."""
from softstone_icons.parts import *

LUCIDE = 'grape'
CATEGORY = 'life'
TAGS = 'fruit, wine, vineyard, berry, food'
STATUS = 'approved'
CURVE = 'berries this small become tiles with our curve, and the bunch a keypad'


def draw():
    rows = ((4.4, 6.8), (12, 6.8), (19.6, 6.8), (8.2, 13.4), (15.8, 13.4), (12, 20))
    return Icon([body(wheel(x, y, 3)) for x, y in rows], line((12, 5), (12, 2, 1), (16.4, 2), ink=True))
