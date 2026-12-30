"""A curled body with its folds, a feeler and a tail."""
from softstone_icons.parts import *

LUCIDE = 'shrimp'
CATEGORY = 'life'
TAGS = 'food, prawn, seafood, sushi, sea'
STATUS = 'approved'


def draw():
    tail = dot(5, 19.4)     # solid in both states: too small for a white inside
    tail.points = [(8.4, 18.2, .8), (8.4, 21.4, .8), (1.4, 23, 1), (3, 19.7, 1), (1.4, 16.4, 1)]
    return Icon(
        body([(1.1, 11.4, 1.6), (9.4, 3.8, (5, 4)), (22.8, 3.8, (8.8, 9)), (22.6, 22.7, (9, 8.6)), (10, 22.7, .8),
              (10, 17.2, .8), (15, 17.2, (2, 1.2)), (15, 14.8, (1.2, 2)), (3.4, 14.8, (5, 1.8))]),
        line((13.6, 13.8), (15.4, 4.8)), line((14.6, 15.4), (21.8, 11.6)), line((14.6, 16.8), (20, 21)),
        dot(10, 10, 1.3), tail,
        line((3.6, 10.8), (2.3, 6.6, 2), (4, 1.6), ink=True),
    )
