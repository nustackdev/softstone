"""The stem and the nodes of git-pull-request. The second way is not there yet, only two dashes of it."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request-draft'
CATEGORY = 'code'
TAGS = 'pr, work in progress, wip, unfinished, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 8), (5.5, 22)),
        line((18.5, 1.5), (18.5, 5.2), heavy=2.4), line((18.5, 8.3), (18.5, 12), heavy=2.4),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 19.2, 3.8)),
    )
