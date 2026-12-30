"""Two chevrons in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-code'
CATEGORY = 'status'
TAGS = 'source, program, snippet, developer'
STATUS = 'approved'


def draw():
    return Icon(
        square(),
        line((9.8, 8.4), (6.6, 12, 1.4), (9.8, 15.6)),
        line((14.2, 8.4), (17.4, 12, 1.4), (14.2, 15.6)),
    )
