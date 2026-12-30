"""A flat board on a foot. Firm corners, big bends make it a pot."""
from softstone_icons.parts import *

LUCIDE = 'monitor'
CATEGORY = 'media'
TAGS = 'screen, desktop, computer, display'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)),
        line((12, 16.5), (12, 21.5), ink=True),
        line((7.5, 21.5), (16.5, 21.5)),
    )
