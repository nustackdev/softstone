"""The board of tv-minimal with the triangle of monitor-play."""
from softstone_icons.parts import *

LUCIDE = 'tv-minimal-play'
CATEGORY = 'media'
TAGS = 'television, video, watch, stream, screen'
STATUS = 'approved'


def draw():
    play = dot(11.7, 10.25)         # solid when outlined: a white inside it would close at 16
    play.points = triangle(11.5, 10.25, 9.6, 90)
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)), play,
        line((7.5, 21.5), (16.5, 21.5), heavy=2.4, filled=((7.5, 21.3), (16.5, 21.3))),
    )
