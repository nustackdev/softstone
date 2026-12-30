"""The stem and the nodes of git-pull-request. The second way is cut off by an x."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request-closed'
CATEGORY = 'code'
TAGS = 'pr, rejected, declined, branch, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 8), (5.5, 22)),
        line((18.5, 11.4), (18.5, 16.4)),
        line((15.2, 1.9), (21.8, 8.5), heavy=2.4), line((21.8, 1.9), (15.2, 8.5), heavy=2.4),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 19.2, 3.8)),
    )
