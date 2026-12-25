"""A full crescent in five folds, its belly to the upper left."""
from nuglyph.parts import *

LUCIDE = 'croissant'
CATEGORY = 'life'
TAGS = 'food, bakery, breakfast, french, pastry'
STATUS = 'draft'


def draw():
    def laid(points):
        return turn(points, -45, 12, 12)
    return Icon(
        body(laid([(8.2, 18.4, 1.6), (2.2, 18.4, 1.8), (1, 4, (9, 8.8)), (23, 4, (8.8, 9)), (21.8, 18.4, 1.8),
                   (15.8, 18.4, 1.6), (15.6, 13, (3, 3)), (8.4, 13, (3, 3))])),
        [line(*laid(p)) for p in (((8.4, 4), (9.6, 13)), ((15.6, 4), (14.4, 13)),
                                  ((1.6, 11.6), (8.2, 15.4)), ((22.4, 11.6), (15.8, 15.4)))],
    )
