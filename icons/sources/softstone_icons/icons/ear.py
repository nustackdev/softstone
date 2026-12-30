"""The shell of an ear that narrows to its lobe. One line follows its edge inside."""
from softstone_icons.parts import *

LUCIDE = 'ear'
CATEGORY = 'people'
TAGS = 'hear, listen, sound, audio'
STATUS = 'approved'


def draw():
    return Icon(
        body([(5.2, 22.8, (4, 3)), (6.4, 15.2, 1.8), (3.6, 11.4, 2), (3.6, 1.2, (7, 8)), (20.6, 1.2, (8, 9)),
              (19.8, 15, (5, 3.6)), (13.6, 22.8, (4.2, 4))]),
        line((9, 10.6), (9, 6, 3), (15.4, 6, 3), (15.4, 12.4, 3.6), (11, 16.8)),
    )
