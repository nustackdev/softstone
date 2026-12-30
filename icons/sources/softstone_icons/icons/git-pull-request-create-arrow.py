"""The stem and the arrow of git-pull-request-arrow. A plus stands where the second node will be."""
from softstone_icons.parts import *

LUCIDE = 'git-pull-request-create-arrow'
CATEGORY = 'code'
TAGS = 'new pr, open, merge request, source control'
STATUS = 'approved'


def draw():
    way = [
        line((12, 5.2), (19.2, 5.2, 4.6), (19.2, 12.2)),
        line((14.8, 1.6), (11.2, 5.2, 2.8), (14.8, 8.8)),
    ]
    return Icon(
        line((4.8, 8), (4.8, 22)), way,
        body(round_form(4.8, 4.8, 3.8)),
        [line(*part.points, heavy=2.4) for part in plus_mark(19.2, 18.5, 3.5)],
    )
