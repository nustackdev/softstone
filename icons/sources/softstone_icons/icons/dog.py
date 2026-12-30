"""A full head with two blunt ears over it. When filled a white line runs down from the crown along each ear."""
from softstone_icons.parts import *

LUCIDE = 'dog'
CATEGORY = 'life'
TAGS = 'pet, animal, puppy'
STATUS = 'approved'


def draw():
    def turned(points):
        return [(24 - p[0], *p[1:]) for p in points]
    ear = [(7.8, 2.4), (7.8, 9, 3.2), (4.5, 13.6)]
    return Icon(
        body(mirror([(4.2, 22.8, (7.6, 7)), (4.2, 14, .8), (1, 14.9, 2.6), (1.1, 1.2, (9.6, 10))])),
        [line(*side(ear), filled=side([(7.8, 2.4), (7.8, 8.4, 2.8), (6, 11)])) for side in (list, turned)],
        dot(9.2, 14), dot(14.8, 14),
        dot(12, 18, 1.5, 1.2),
    )
