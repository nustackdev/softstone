"""Two cherries on their stems under one leaf."""
from softstone_icons.parts import *

LUCIDE = 'cherry'
CATEGORY = 'life'
TAGS = 'fruit, food, berry, sweet, summer'
STATUS = 'approved'
CURVE = 'cherries this small become tiles with our curve'


def draw():
    return Icon(
        body(wheel(6, 17.8, 5)), body(wheel(18, 17.8, 5)),
        line((6.6, 13.6), (7.6, 6.6, 4), (12.2, 2)), line((17.4, 13.6), (15.4, 7, 3), (11.6, 2)),
        over(body([(11.6, 1.2, 1.2), (19.4, 1.2, (5, 4.4)), (22.8, 8.2, 1.2), (15.6, 7.8, (5, 4.4))])),
    )
