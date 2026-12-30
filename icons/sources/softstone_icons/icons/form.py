"""Two fields, each with its label above."""
from softstone_icons.parts import *

LUCIDE = 'form'
CATEGORY = 'layout'
TAGS = 'input, fields, survey, fill in'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.5, 2.2), (13, 2.2)), body(box(1.5, 4.9, 22.5, 10.9, 2)),
        line((1.5, 13.9), (9, 13.9)), body(box(1.5, 16.6, 22.5, 22.6, 2)),
    )
