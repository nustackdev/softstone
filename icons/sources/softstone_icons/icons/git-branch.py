"""Two nodes and a bend that leaves the stem well above the lower one."""
from softstone_icons.parts import *

LUCIDE = 'git-branch'
CATEGORY = 'code'
TAGS = 'version, fork, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 2), (5.5, 16)),
        body(round_form(5.5, 19.2, 3.8)),
        body(round_form(18.5, 4.8, 3.8)),
        line((18.5, 7.6), (18.5, 12, (2.6, 4.6)), (5.5, 12)),
    )
