"""A line and a dot in a soft triangle."""
from softstone_icons.parts import *

LUCIDE = 'triangle-alert'
CATEGORY = 'status'
TAGS = 'warning, caution, danger, attention'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(12, 13.59, 27.4)), line((12, 8), (12, 13)), dot(12, 16.6))
