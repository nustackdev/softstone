"""The monitor struck through. Right of the stem the board goes, it would leave a crumb."""
from softstone_icons.parts import *

LUCIDE = 'monitor-off'
CATEGORY = 'media'
TAGS = 'screen, desktop, disabled, no signal, display'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)), line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)),
        clear(box(13, 13, 16.2, 19, 0)), slash(),
    )
