"""A single full banana: a crescent with a short stem and a blunt tip."""
from softstone_icons.parts import *

LUCIDE = 'banana'
CATEGORY = 'life'
TAGS = 'fruit, food, yellow, potassium, monkey'
STATUS = 'approved'


def draw():
    return Icon(
        body([(15, 4.2, 1), (19.6, 4.2, (1, 2)), (22.9, 9.6, (4, 5)), (20.6, 19.8, (5.4, 6)), (9.6, 22.9, (5.4, 4)),
              (2.2, 21, 1.4), (1.1, 16.6, 1.4), (10.8, 14.8, (5, 3.4)), (15, 10.4, (2.6, 3))]),
        line((17, 2.2), (17.3, 5.2), ink=True),
    )
