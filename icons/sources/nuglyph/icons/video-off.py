"""Off: the wedge that names the camera stays, the lines end along the slash."""
from nuglyph.parts import *

LUCIDE = 'video-off'
CATEGORY = 'media'
TAGS = 'no camera, disabled, call, off'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 15.5, 19.5, FIRM, FIRM, FIRM, 5)),
        body([(13.5, 10.4, .3), (22.5, 5, 2.4), (22.5, 19, 1), (13.5, 13.6, .3)]),
        opening([(16.3, 12.2), (20.5, 15), (20.5, 20), (16.3, 20)]),
        clear(box(20, 16.4, 25, 25, 0)),
        slash(),
    )
