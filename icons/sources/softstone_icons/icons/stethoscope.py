"""Two ear pieces on one loop, and a tube that ends in a disc."""
from softstone_icons.parts import *

LUCIDE = 'stethoscope'
CATEGORY = 'life'
TAGS = 'doctor, medical, health, hospital'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.6, 2.4), (2.4, 2.4, 1.8), (2.4, 14, (5.6, 5)), (12.6, 14, (5, 5.6)), (12.6, 2.4, 1.8), (9.4, 2.4)),
        line((7.5, 14), (7.5, 21.6, 5), (19.4, 21.6, 5), (19.4, 12), ink=True),
        body(round_form(19.4, 9.8, 3.6)),
    )
