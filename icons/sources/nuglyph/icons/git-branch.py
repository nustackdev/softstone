"""Two ends and a bend that leaves the stem."""
from nuglyph.parts import *

LUCIDE = 'git-branch'
CATEGORY = 'code'
TAGS = 'version, fork, source control'
STATUS = 'draft'


def draw():
    return Icon(
        line((5.5, 2), (5.5, 16)),
        body(round_form(5.5, 18.8, 3.8)),
        body(round_form(18.5, 5.4, 3.8)),
        line((18.5, 8.2), (18.5, 12.4, 5.5), (5.5, 12.4)),
    )
