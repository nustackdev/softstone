"""A dot and three waves around it, each wave one bend."""
from softstone_icons.parts import *

LUCIDE = 'wifi'
CATEGORY = 'code'
TAGS = 'wireless, network, internet, signal, connection'
STATUS = 'approved'


def draw():
    waves = (4.4, 13.4, 16.6, 5.4), (7.8, 8, 13.3, 9.4), (10.5, 2.7, 9.4, 12.3)
    return Icon(
        dot(12, 20.2, 1.9),
        [line((12 - w, low), (12, top, bend), (12 + w, low), heavy=2.4) for w, top, low, bend in waves],
        sign=True,
    )
