"""The house with a plug in it. Its cord leaves through the ground."""
from softstone_icons.parts import *

LUCIDE = 'house-plug'
CATEGORY = 'things'
TAGS = 'smart home, energy, power, electricity'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, 1, 3.8), (22.5, 9.9, 4), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 9.9, 4)]),
        hole(box(7.5, 11, 16.5, 18, 1.4, 1.4, 3.6, 3.6)),
        line((9.8, 7.4), (9.8, 11.6)), line((14.2, 7.4), (14.2, 11.6)), line((12, 17), (12, 22.5)),
    )
