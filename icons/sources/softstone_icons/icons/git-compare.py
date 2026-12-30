"""Two nodes, each with a way that bends toward the other. The same from above and from below."""
from softstone_icons.parts import *

LUCIDE = 'git-compare'
CATEGORY = 'code'
TAGS = 'diff, changes, versions, source control'
STATUS = 'approved'


def draw():
    way = [(12, 4.8), (18.5, 4.8, 4.6), (18.5, 16)]
    return Icon(
        line(*way), line(*turn(way, 180)),
        body(round_form(5.5, 4.8, 3.8)),
        body(round_form(18.5, 19.2, 3.8)),
    )
