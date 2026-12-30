"""A page with two angle brackets."""
from softstone_icons.parts import *

LUCIDE = 'file-code'
CATEGORY = 'files'
TAGS = 'script, source, program'
STATUS = 'approved'


def draw():
    return Icon(page(), line((10.2, 12.6), (7.9, 15.6, .8), (10.2, 18.6)),
                line((13.8, 12.6), (16.1, 15.6, .8), (13.8, 18.6)))
