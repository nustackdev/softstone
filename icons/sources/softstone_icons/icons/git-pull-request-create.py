"""The stem and the second way of git-pull-request. A plus stands where the second node will be."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request-create'
CATEGORY = 'code'
TAGS = 'new pr, open, merge request, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 8), (5.5, 22)),
        line((11.8, 4.8), (18.5, 4.8, 4.6), (18.5, 12.2)),
        body(round_form(5.5, 4.8, 3.8)),
        [line(*part.points, heavy=2.4) for part in plus_mark(18.5, 18.5, 3.5)],
    )
