"""The two nodes of git-branch, and a minus in the free corner."""
from softstone_icons.parts import *

LUCIDE = 'git-branch-minus'
CATEGORY = 'code'
TAGS = 'delete branch, remove, version, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 2), (5.5, 16)),
        body(round_form(5.5, 19.2, 3.8)),
        body(round_form(18.5, 4.8, 3.8)),
        line((18.5, 7.6), (18.5, 12, (2.6, 4.6)), (5.5, 12)),
        [line(*part.points, heavy=2.4) for part in minus_mark(18.5, 19.2, 3.5)],
    )
