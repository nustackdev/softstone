"""A phone and the two waves of volume-2."""
from softstone_icons.parts import *

LUCIDE = 'smartphone-nfc'
CATEGORY = 'media'
TAGS = 'contactless, pay, tap, wireless, mobile'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3.3, 11.5, 20.7, 2.8, 2.8, 4, 4)),
        line((15.4, 7.2), (18.2, 12, 5.4), (15.4, 16.8), heavy=2.4),
        line((18.8, 3.6), (22.9, 12, 9), (18.8, 20.4), heavy=2.4, filled=((18.7, 3.7), (22.8, 12, 9), (18.7, 20.3))),
    )
