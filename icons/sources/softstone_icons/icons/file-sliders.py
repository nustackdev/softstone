"""A page with two tracks and their handles. The slanted corner is enough: a fold would touch a handle."""
from softstone_icons.parts import *

LUCIDE = 'file-sliders'
CATEGORY = 'files'
TAGS = 'document settings, options, adjust, configuration'
STATUS = 'approved'


def draw():
    return Icon(
        page(fold=False), line((6.8, 10.3), (16.7, 10.3)), line((9.8, 7.8), (9.8, 12.8)),
        line((6.8, 16.6), (16.7, 16.6)), line((14.2, 14.1), (14.2, 19.1)),
    )
