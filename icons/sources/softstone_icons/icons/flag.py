"""A sheet that waves from its pole."""
from softstone_icons.parts import *

LUCIDE = 'flag'
CATEGORY = 'things'
TAGS = 'mark, report, goal, country'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 3.6, 1.6), (8, 1.2, 3.6), (15.4, 5, 3.6), (22, 3.2, 2.2),
              (22, 14.2, 2.4), (15.6, 17, 3.6), (8, 13.2, 3.4), (3, 15.4, .3)]),
        line((4, 4.5), (4, 22.7), ink=True),
    )
