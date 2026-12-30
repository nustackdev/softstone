"""A line and a dot in a shield."""
from softstone_icons.parts import *

LUCIDE = 'shield-alert'
CATEGORY = 'status'
TAGS = 'security, risk, warning, vulnerable'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        line((12, 6.6), (12, 12.4)),
        dot(12, 16),
    )
