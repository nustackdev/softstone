"""A page with the T of type."""
from softstone_icons.parts import *

LUCIDE = 'file-type'
CATEGORY = 'files'
TAGS = 'font, text, letter, typography'
STATUS = 'approved'


def draw():
    return Icon(page(), line((7.6, 13.4), (16.4, 13.4)), line((12, 13.4), (12, 19.2)))
