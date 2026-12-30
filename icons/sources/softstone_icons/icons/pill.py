"""A capsule on a slant, parted in the middle."""
from softstone_icons.parts import *

LUCIDE = 'pill'
CATEGORY = 'life'
TAGS = 'medicine, drug, tablet, medication, health'
STATUS = 'approved'


def draw():
    ends = (5.3, 8.4), (8.4, 5.3)
    return Icon(
        body(turn(box(.2, 6.7, 23.8, 17.3, *ends, *ends), -45)),
        line(*turn([(12, 6.7), (12, 17.3)], -45)),
    )
