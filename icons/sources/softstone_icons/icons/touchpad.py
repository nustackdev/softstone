"""A flat pad with two buttons below."""
from softstone_icons.parts import *

LUCIDE = 'touchpad'
CATEGORY = 'media'
TAGS = 'trackpad, mouse, laptop, input'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 3, 22.5, 21, FIRM)), line((1.5, 14.5), (22.5, 14.5)), line((12, 14.5), (12, 21)))
