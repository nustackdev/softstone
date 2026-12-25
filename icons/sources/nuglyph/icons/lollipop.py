"""A round candy with a swirl on a stick."""
from nuglyph.parts import *

LUCIDE = 'lollipop'
CATEGORY = 'life'
TAGS = 'candy, sweet, sugar, treat'
STATUS = 'draft'


def draw():
    return Icon(
        body(round_form(10.2, 10.2, 9.2)),
        line((10.2, 9.8), (10.2, 13.6, 2), (14.4, 13.6, 2.1), (14.4, 6, (4, 4.2)), (6, 6, (4.2, 4)), (6, 13.8)),
        line((16.6, 16.6), (22, 22), ink=True),
    )
