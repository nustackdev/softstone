"""A full body with a dent above, a narrower foot and a leaf."""
from softstone_icons.parts import *

LUCIDE = 'apple'
CATEGORY = 'life'
TAGS = 'fruit, food, health, snack'
STATUS = 'approved'


def draw():
    leaf = dot(14.4, 3)     # solid in both states: too small for a white inside
    leaf.points = [(11.9, 5, .6), (11.9, 1, (3.3, 3.2)), (16.1, 1, .6), (16.1, 5, (3.3, 3.2))]
    return Icon(
        body(mirror([(12, 22.1, 1.4), (9.2, 22.9, 1), (4, 22.9, (4.6, 9)), (.8, 7.4, (7.4, 6)), (8.6, 5.9, 1.8),
                     (12, 8.4, 1.8)])),
        leaf,
    )
