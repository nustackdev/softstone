"""A speaker in front of a monitor, on one ground."""
from softstone_icons.parts import *

LUCIDE = 'monitor-speaker'
CATEGORY = 'media'
TAGS = 'screen, devices, audio, sound, desktop'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 5, 18, 17, FIRM)), line((4.6, 21.5), (9.4, 21.5)),
        over(body(box(11.5, 1.5, 22.5, 22.5, 3))), dot(17, 6.6), dot(17, 15.4, 1.95),
    )
