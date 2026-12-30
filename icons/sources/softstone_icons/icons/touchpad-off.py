"""Off: of the two buttons the left one stays."""
from softstone_icons.parts import *

LUCIDE = 'touchpad-off'
CATEGORY = 'media'
TAGS = 'trackpad, disabled, mouse, input'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)), line((1.5, 14.5), (7.4, 14.5, .3), (7.4, 21)), slash(),
    )
