"""A tall dome on a jaw, with two large eyes and a nose."""
from softstone_icons.parts import *

LUCIDE = 'skull'
CATEGORY = 'life'
TAGS = 'death, danger, poison, bones, toxic'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(6.4, 22.8, 1.8), (6.4, 19, .9), (2.6, 17.4, (3, 3.8)), (2.6, 1.2, (8.8, 9.4))])),
        dot(8.5, 11.4, 2.3, 2.4), dot(15.5, 11.4, 2.3, 2.4),
        dot(12, 17, 1.2, 1.3),
    )
