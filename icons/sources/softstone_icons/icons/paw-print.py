"""Four toes and a wide pad."""
from softstone_icons.parts import *

LUCIDE = 'paw-print'
CATEGORY = 'life'
TAGS = 'animal, pet, dog, cat, track'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(4.8, 22.6, (5, 5.4)), (6.8, 11, (5.2, 5.6))])),
        dot(8.6, 4.4, 2.2, 2.8), dot(15.4, 4.4, 2.2, 2.8), dot(3.4, 10.4, 2.1, 2.6), dot(20.6, 10.4, 2.1, 2.6),
    )
