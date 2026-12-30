"""A thick steak with its round bone, and the edge along its lower side."""
from softstone_icons.parts import *

LUCIDE = 'beef'
CATEGORY = 'life'
TAGS = 'food, steak, meat, barbecue, butcher'
STATUS = 'approved'


def draw():
    return Icon(
        body([(6, 1.2, (7, 4.6)), (22, 1.2, (6, 7)), (22.8, 19.8, (8, 8)), (8.6, 22.7, (6, 4)),
              (1.4, 22, 3), (1.4, 12.2, 3)]),
        line((1.6, 16.4), (8, 17.8, 3), (18.6, 14.8, (5, 3)), (22.6, 11.4)),
        line(*round_form(12.4, 8.8, 2.8), closed=True),
    )
