"""A cake on a plate with its icing and three candles."""
from softstone_icons.parts import *

LUCIDE = 'cake'
CATEGORY = 'life'
TAGS = 'birthday, party, celebration, dessert'
STATUS = 'approved'


def draw():
    wave = [(3, 15), (5.4, 15, .8), (8.7, 17.4, 1.2), (12, 15, 1.2), (15.3, 17.4, 1.2), (18.6, 15, .8), (21, 15)]
    return Icon(
        body(box(2.4, 10.4, 21.6, 22.6, 4, 4, .6, .6)),
        line(*wave, hinge=(1.8, 1.8)),
        line((1.2, 21.6), (22.8, 21.6), ink=True),
        [[line((x, 5.6), (x, 11), ink=True), dot(x, 2.4, 1.2)] for x in (6.8, 12, 17.2)],
    )
