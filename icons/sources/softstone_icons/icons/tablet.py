"""The body of smartphone, wider, with its line."""
from softstone_icons.parts import *

LUCIDE = 'tablet'
CATEGORY = 'media'
TAGS = 'ipad, device, mobile, screen'
STATUS = 'approved'


def draw():
    return Icon(body(box(2.8, 1.3, 21.2, 22.7, 3.4, 3.4, 5.4, 5.4)), line((9.4, 17.8), (14.6, 17.8)))
