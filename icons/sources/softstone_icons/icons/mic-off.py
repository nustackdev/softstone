"""Off: the upper half of the capsule leans on the slash and stays open. The cradle runs into the slash past its stem,
its right arm ends well above."""
from softstone_icons.parts import *

LUCIDE = 'mic-off'
CATEGORY = 'media'
TAGS = 'mute, silent, microphone, sound off'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(7.5, 1.2, 16.5, 15.6, (5.5, 4.5), (4.5, 5.5), (5.5, 4.5), (4.5, 5.5))),
        clear([(-2, -2), (24, 24), (-2, 24)]),
        line((4.5, 10.5), (4.5, 18.6, 7), (19.5, 18.6, 7), (19.5, 10.5)),
        clear([(14.8, 14.8), (24, 14.8), (24, 24)]),
        line((12, 18.6), (12, 22.8)),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
