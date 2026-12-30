"""Two halves of a bun with a wavy filling between them."""
from softstone_icons.parts import *

LUCIDE = 'hamburger'
CATEGORY = 'life'
TAGS = 'food, burger, fast food, lunch, menu'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.8, 1.4, 22.2, 9.8, (6.6, 8.6), (8.6, 6.6), 1.6, 1.6)),
        line((1.4, 12.7), (5, 12.7, 1.6), (8.5, 14.2, 1.8), (12, 12.7, 1.8), (15.5, 14.2, 1.8),
             (19, 12.7, 1.6), (22.6, 12.7), heavy=2.4),
        body(box(1.8, 17, 22.2, 22.7, 1, 1, 4, 4)),
    )
