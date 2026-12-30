"""A round house with one winding on a flat foot, a raised neck and two feelers."""
from softstone_icons.parts import *

LUCIDE = 'snail'
CATEGORY = 'life'
TAGS = 'slow, animal, garden, shell'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 22.8, .9), (1.2, 20.8, .9), (17.4, 20.8, 2), (17.4, 9.4, 2.4), (23, 9.4, 2.4), (23, 22.8, 6.4)],
             white=[(19.4, 11.4, .7), (21, 11.4, .7), (21, 19.4, 1), (19.4, 20.8, .5)]),
        over(body(round_form(8.4, 11.6, 7.4, 7.5))),
        line((18, 5), (20.1, 9.9), (22.2, 5), ink=True),
        line((8.1, 13.6), (5.6, 13.6, (1.3, 1.6)), (5.6, 8.7, (2.4, 2.4)), (10.8, 8.7, (2.6, 3)), (10.8, 18)),
    )
