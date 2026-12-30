"""A stem with its node, and a second way that bends down into a node of its own."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request'
CATEGORY = 'code'
TAGS = 'pr, review, branch, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 8), (5.5, 22)),
        line((11.8, 4.8), (18.5, 4.8, 4.6), (18.5, 16)),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 19.2, 3.8)),
    )
