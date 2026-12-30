"""A dome on its plate with a button to press."""
from softstone_icons.parts import *

LUCIDE = 'concierge-bell'
CATEGORY = 'life'
TAGS = 'hotel, reception, service, ring, desk'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(2.4, 6, 21.6, 17.4, (9.6, 9), (9, 9.6), 1, 1)),
        line((12, 2.4), (12, 7), ink=True), line((8.6, 2.4), (15.4, 2.4)),
        line((1.4, 20.8), (22.6, 20.8)),
    )
