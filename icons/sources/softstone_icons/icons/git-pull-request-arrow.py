"""A stem with its node, and the arrow of git-compare-arrows, which comes from a node of its own."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request-arrow'
CATEGORY = 'code'
TAGS = 'pr, merge request, review, source control'
STATUS = 'approved'


def draw():
    way = [
        line((12, 5.2), (19.2, 5.2, 4.6), (19.2, 16)),
        line((14.8, 1.6), (11.2, 5.2, 2.8), (14.8, 8.8)),
    ]
    return Icon(
        line((4.8, 8), (4.8, 22)), way,
        body(round_form(4.8, 4.8, 3.8)),
        body(round_form(19.2, 19.2, 3.8)),
    )
