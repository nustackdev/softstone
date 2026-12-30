"""A gable on three columns and a step."""
from softstone_icons.parts import *

LUCIDE = 'landmark'
CATEGORY = 'things'
TAGS = 'bank, museum, government, institution'
STATUS = 'approved'


def draw():
    return Icon(
        body([(2, 9.8, 1.2), (2, 7.6, 1), (12, .5, 2.6), (22, 7.6, 1), (22, 9.8, 1.2)],
             white=[(5.2, 7.8, 1.75), (12, 2.95, 2), (18.8, 7.8, 1.75)]),
        [line((x, 11.8), (x, 18.6), heavy=2.8) for x in (5.4, 12, 18.6)],
        line((1.6, 21.6), (22.4, 21.6)),
    )
