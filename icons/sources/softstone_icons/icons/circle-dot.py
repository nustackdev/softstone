"""One large dot in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-dot'
CATEGORY = 'status'
TAGS = 'radio, selected, issue, record'
STATUS = 'approved'


def draw():
    return Icon(circle(), dot(12, 12, 2.4))
