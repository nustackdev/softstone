"""Two nodes. The arm leaves the stem at a clear angle and turns once into the other node."""
from softstone_icons.parts import *

LUCIDE = 'git-merge'
CATEGORY = 'code'
TAGS = 'combine, join, branch, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 8), (5.5, 22)),
        line((5.5, 10), (13, 17.5, 4.4), (16, 17.5)),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 17.5, 3.8)),
    )
