"""Half a slice with its peel and three wedges, laid at a slant."""
from nuglyph.parts import *

LUCIDE = 'citrus'
CATEGORY = 'life'
TAGS = 'fruit, orange, lemon, lime, vitamin, juice'
STATUS = 'draft'


def draw():
    def laid(points):
        return turn(points, 45, 12, 12)
    return Icon(
        body(laid([(-.5, 8.4, 1.4), (24.5, 8.4, 1.4), (23.3, 20.6, (11.2, 11.2)), (.7, 20.6, (11.6, 11.2))])),
        line(*laid([(4.2, 9.2), (4.7, 16, (6.2, 7.2)), (19.3, 16, (7.2, 6.4)), (19.8, 9.2)])),
        line(*laid([(10, 9.2), (9, 15.8)])), line(*laid([(14, 9.2), (15, 15.8)])),
    )
