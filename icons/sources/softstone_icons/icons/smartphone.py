"""A tall body with a short line below.
The upper corners are smaller than FIRM: four alike make it a bar of soap."""
from softstone_icons.parts import *

LUCIDE = 'smartphone'
CATEGORY = 'media'
TAGS = 'phone, mobile, device'
STATUS = 'approved'


def draw():
    return Icon(body(box(4.5, 1.3, 19.5, 22.7, 3.2, 3.2, 5, 5)), line((10.2, 17.8), (13.8, 17.8)))
