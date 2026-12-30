"""Five folds that lie over each other, the widest one in the middle, its belly to the upper left."""
from softstone_icons.parts import *

LUCIDE = 'croissant'
CATEGORY = 'life'
TAGS = 'food, bakery, breakfast, french, pastry'
STATUS = 'approved'


def draw():
    def laid(points):
        return turn(points, -45, 12, 12)

    def flip(points):
        return [(24 - x, y, bend[::-1] if isinstance(bend, tuple) else bend) for x, y, bend in reversed(points)]

    middle = [(6.4, 3.8, 1.6), (12, .8, (4.8, 4.8)), (17.6, 3.8, 1.6), (14.4, 17.4, 2), (9.6, 17.4, 2)]
    fold = [(1.4, 10, 1.4), (3.2, 4.4, (3.4, 3.6)), (9, 2.8, .6), (11.4, 14, .6), (6.8, 15.8, 1.6)]
    tip = [(3, 9.6, .6), (8.4, 14.6, .6), (5.6, 17.6, 1.8), (1, 17.6, (3, 2.6)), (.6, 11.6, (1.6, 2.6))]
    parts = [body(laid(tip)), body(laid(flip(tip)))]
    for f in (fold, flip(fold), middle):
        parts += [clear(laid(f)), body(laid(f))]
    creases = [((7.5, 4), (9.9, 14.4)), ((2.3, 9.4), (6, 13.4))]
    creases += [[(24 - x, y) for x, y in c] for c in creases]
    return Icon(parts, [seam(*laid(c), longer=(2, 0)) for c in creases])
