"""Six grapes in rows of three, two and one, under a short twig."""
from nuglyph.parts import *

LUCIDE = 'grape'
CATEGORY = 'life'
TAGS = 'fruit, wine, vineyard, berry, food'
STATUS = 'draft'


def draw():
    rows = ((4.4, 6.8), (12, 6.8), (19.6, 6.8), (8.2, 13.5), (15.8, 13.5), (12, 20.2))
    return Icon([body(round_form(x, y, 2.8)) for x, y in rows], line((12, 5), (12, 2, 1), (16.4, 2), ink=True))
