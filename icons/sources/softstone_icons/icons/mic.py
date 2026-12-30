"""A capsule in a cradle on a stem."""
from softstone_icons.parts import *

LUCIDE = 'mic'
CATEGORY = 'media'
TAGS = 'microphone, voice, record, speak'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(7.5, 1.2, 16.5, 15.6, (5.5, 4.5), (4.5, 5.5), (5.5, 4.5), (4.5, 5.5))),
        line((4.5, 10.5), (4.5, 18.6, 7), (19.5, 18.6, 7), (19.5, 10.5)),
        line((12, 18.6), (12, 22.8)),
    )
