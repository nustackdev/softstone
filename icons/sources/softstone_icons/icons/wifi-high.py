"""The wifi without its largest wave. Nothing moves."""
from softstone_icons.parts import *

LUCIDE = 'wifi-high'
CATEGORY = 'code'
TAGS = 'wireless, network, good signal, connection'
STATUS = 'approved'


def draw():
    waves = (4.4, 13.4, 16.6, 5.4), (7.8, 8, 13.3, 9.4)
    return Icon(
        dot(12, 20.2, 1.9),
        [line((12 - w, low), (12, top, bend), (12 + w, low), heavy=2.4) for w, top, low, bend in waves],
        sign=True,
    )
