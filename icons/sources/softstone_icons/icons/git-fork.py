"""Two nodes whose ways meet, and one stem from there to the third."""
from softstone_icons.parts import *

LUCIDE = 'git-fork'
CATEGORY = 'code'
TAGS = 'copy, split, repository, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 7.6), (5.5, 12, (2.6, 4.6)), (18.5, 12, (4.6, 2.6)), (18.5, 7.6)),
        line((12, 12), (12, 16.4)),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 4.8, 3.8)),
        body(round_form(12, 19.2, 3.8)),
    )
