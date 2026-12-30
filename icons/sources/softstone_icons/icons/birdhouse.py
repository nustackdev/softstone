"""A house that narrows to its floor, with a round door, on a pole."""
from softstone_icons.parts import *

LUCIDE = 'birdhouse'
CATEGORY = 'life'
TAGS = 'nest, bird, garden, home'
STATUS = 'approved'


def draw():
    return Icon(
        body([(6.4, 19.2, 1), (4.6, 5.7), (12, .9, 2.4), (19.4, 5.7), (17.6, 19.2, 1)]),
        line((1.6, 8.6), (12, 1.9, 2.4), (22.4, 8.6), ink=True),
        line((3.8, 18.2), (20.2, 18.2), ink=True),
        line((12, 18.2), (12, 23), ink=True),
        dot(12, 11.6, 2.4),
    )
