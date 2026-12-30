"""Two nodes, each with an arrow that bends toward the other. The same from above and from below. The nodes stand as far
apart as in git-graph, the heads need the room."""
from softstone_icons.parts import *

LUCIDE = 'git-compare-arrows'
CATEGORY = 'code'
TAGS = 'diff, changes, swap, versions, source control'
STATUS = 'approved'


def draw():
    way = [
        line((12, 5.2), (19.2, 5.2, 4.6), (19.2, 16)),
        line((14.8, 1.6), (11.2, 5.2, 2.8), (14.8, 8.8)),
    ]
    return Icon(
        way, [line(*turn(part.points, 180)) for part in way],
        body(round_form(4.8, 4.8, 3.8)),
        body(round_form(19.2, 19.2, 3.8)),
    )
