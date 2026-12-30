"""A low box with two lights, its antenna, and two waves, each one bend."""
from softstone_icons.parts import *

LUCIDE = 'router'
CATEGORY = 'code'
TAGS = 'wireless, network, modem, internet, access point'
STATUS = 'approved'


def draw():
    x = 14.6
    waves = (3.6, 5.8, 8.6, 4.3), (7.4, .7, 5.3, 8.6)
    return Icon(
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(6.4, 17.75, 1.2), dot(10.6, 17.75, 1.2),
        line((x, 9.9), (x, 14), ink=True),
        [line((x - w, low), (x, top, bend), (x + w, low), heavy=2.4,
              filled=((x - w + .2, low + .1), (x, top + .2, bend), (x + w - .2, low + .1)))
         for w, top, low, bend in waves],
    )
