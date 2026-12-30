"""The board of monitor with a stop square."""
from softstone_icons.parts import *

LUCIDE = 'monitor-stop'
CATEGORY = 'media'
TAGS = 'screen, desktop, video, end, recording'
STATUS = 'approved'


def draw():
    stop = dot(12, 10.25)         # solid when outlined, like the triangle of monitor-play
    stop.points = box(9, 7.25, 15, 13.25, 1.4)
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), stop,
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
