"""The board of monitor with a play triangle."""
from softstone_icons.parts import *

LUCIDE = 'monitor-play'
CATEGORY = 'media'
TAGS = 'video, watch, stream, screen, demo'
STATUS = 'approved'


def draw():
    play = dot(11.7, 10.25)         # solid when outlined: a white inside it would close at 16
    play.points = triangle(11.5, 10.25, 9.6, 90)
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)),
        play,
        line((12, 16.5), (12, 21.5), ink=True),
        line((7.5, 21.5), (16.5, 21.5)),
    )
