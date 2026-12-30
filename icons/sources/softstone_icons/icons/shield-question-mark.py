"""The question mark of circle-question-mark in a shield, a little smaller."""
from softstone_icons.parts import *

LUCIDE = 'shield-question-mark'
CATEGORY = 'status'
TAGS = 'security, unknown, unsure, help'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])),
        line((9.3, 7.9), (14.7, 7.9, 2.5), (14.7, 11, 1.8), (12, 11.8, 1.1), (12, 13.3)),
        dot(12, 16.4),
    )
