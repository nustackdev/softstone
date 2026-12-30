"""A full bulb on a neck, the socket stands apart."""
from softstone_icons.parts import *

LUCIDE = 'lightbulb'
CATEGORY = 'things'
TAGS = 'idea, tip, hint, insight'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(8, 18.2, 1.4), (8, 14.8, 1.8), (3.3, 11.2, (3.3, 3.8)), (4.5, 1, (6.4, 7.5))])),
        line((8.6, 21.9), (15.4, 21.9), filled=((8.6, 21.6), (15.4, 21.6)), heavy=2.8),
    )
