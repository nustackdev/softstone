"""Off: the wedge that names the camera stays, the lines end along the slash.
The corners the slash takes are plain, so what is left of their sides ends flat."""
from softstone_icons.parts import *

LUCIDE = 'video-off'
CATEGORY = 'media'
TAGS = 'no camera, disabled, call, off'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 15.5, 19.5, .3, 3.4, .3, 5)),
        body([(13.5, 10.6, .3), (22.5, 5, 2.4), (22.5, 19, 1), (13.5, 13.4, .3)]),
        opening([(16.3, 12.2), (20.5, 15), (20.5, 20), (16.3, 20)]),
        clear(box(13.2, 16.4, 25, 25, 0)), clear(box(0, 3, 3.6, 7.3, 0)), clear(box(6, 3, 10.3, 7, 0)),
        slash(),
    )
