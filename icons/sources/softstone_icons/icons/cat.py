"""A full round head. The ears stand on it, blunt and a little narrower than the cheeks. Two eyes and a nose."""
from softstone_icons.parts import *

LUCIDE = 'cat'
CATEGORY = 'life'
TAGS = 'pet, animal, kitten'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.2, 22.4, (10.8, 10.6)), (1.2, 10.4, (1.6, 1.4)), (2.9, 7.6, 1.4), (2.5, .1, (3.6, 3.5)),
                     (9, 4.9, 2)])),
        dot(8, 13), dot(16, 13),
        dot(12, 17.2, 1.5, 1.2),
    )
