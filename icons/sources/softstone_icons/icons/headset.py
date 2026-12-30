"""The band and cups of `headphones`, higher, and a microphone that comes round from the right cup."""
from softstone_icons.parts import *

LUCIDE = 'headset'
CATEGORY = 'people'
TAGS = 'support, call center, help, agent'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 14), (2.5, 2, (8.6, 9.5)), (21.5, 2, (9.5, 8.6)), (21.5, 14), ink=True),
        line((21.5, 14), (21.5, 21.8, 3.4), (12, 21.8), ink=True),
        body(box(1.5, 10.6, 7.9, 18.6, .3, 1.8, 2.4, 3)),
        body(box(16.1, 10.6, 22.5, 18.6, 1.8, .3, .3, 2.4)),
    )
