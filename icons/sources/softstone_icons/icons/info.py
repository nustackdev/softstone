"""A dot and a line in a round body: circle-alert upside down."""
from softstone_icons.parts import *

LUCIDE = 'info'
CATEGORY = 'status'
TAGS = 'information, about, help, details'
STATUS = 'approved'


def draw():
    return Icon(circle(), dot(12, 7.2), line((12, 11), (12, 17.4)))
