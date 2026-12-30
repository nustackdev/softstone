"""A lip and a slim neck on a full body with two ears, standing on a foot."""
from softstone_icons.parts import *

LUCIDE = 'amphora'
CATEGORY = 'life'
TAGS = 'vase, jar, ancient, greek, pottery, history'
STATUS = 'approved'


def draw():
    jar = mirror([(8.8, 22.8, .3), (8.8, 20.6, 1), (4, 16.2, (4.8, 2.8)), (4, 9.7, (3.6, 3.8)),
                  (8.8, 8.3, 1.2), (8.8, 1.2, .3)])
    ear = [(9.2, 5.8), (4.2, 5.8, 2), (4.2, 10, 2), (7.4, 10)]
    return Icon(
        body(jar),
        line(*ear, ink=True), line(*[(24 - x, *p) for x, *p in ear], ink=True),
        line((7, 2.2), (17, 2.2), ink=True),
        line((7, 21.8), (17, 21.8), ink=True),
    )
