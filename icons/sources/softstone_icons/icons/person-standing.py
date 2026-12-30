"""A round head, open arms, a body and two legs."""
from softstone_icons.parts import *

LUCIDE = 'person-standing'
CATEGORY = 'people'
TAGS = 'human, man, woman, stand, accessibility'
STATUS = 'approved'


def draw():
    return Icon(
        dot(12, 3.4, 2.2),
        line((4.6, 8.2), (12, 10.4, 3), (19.4, 8.2)),
        line((12, 10), (12, 15)),
        line((7.8, 22.6), (12, 14.4, 1), (16.2, 22.6)),
        sign=True,
    )
