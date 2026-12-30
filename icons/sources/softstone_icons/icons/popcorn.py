"""A striped tub that narrows to its foot, full to over the rim."""
from softstone_icons.parts import *

LUCIDE = 'popcorn'
CATEGORY = 'life'
TAGS = 'food, cinema, movie, snack, film'
STATUS = 'approved'


def draw():
    return Icon(
        body([(2, 13), (2, 4.6, (3, 3)), (6.4, 4.6, (1.2, .8)), (6.4, 1.2, (2, 2.4)), (11, 1.2, (2, 1)), (12, 2.8, 1),
              (13, 1.2, (1, 2)), (17.6, 1.2, (2.4, 2)), (17.6, 4.6, (.8, 1.2)), (22, 4.6, (3, 3)), (22, 13)]),
        over(body([(2.4, 10.6, 1), (21.6, 10.6, 1), (19, 22.7, 2.6), (5, 22.7, 2.6)])),
        line((9.2, 11.6), (9.9, 21.7)), line((14.8, 11.6), (14.1, 21.7)),
    )
