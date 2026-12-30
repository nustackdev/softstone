"""The house with the dot and two waves of wifi in it."""
from softstone_icons.parts import *

LUCIDE = 'house-wifi'
CATEGORY = 'things'
TAGS = 'smart home, network, internet, wireless'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, 1, 3.8), (22.5, 9.9, 4), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 9.9, 4)]),
        dot(12, 17.6, 1.35), line((8.7, 14.6), (12, 12.2, 3.8), (15.3, 14.6)),
        line((7.2, 11), (12, 7.8, 5.4), (16.8, 11)),
    )
