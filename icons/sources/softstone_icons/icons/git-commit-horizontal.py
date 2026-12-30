"""One node on a line, as in folder-git-2. Filled, the node is solid."""
from softstone_icons.parts import *

LUCIDE = 'git-commit-horizontal'
CATEGORY = 'code'
TAGS = 'version, save, history, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((1.5, 12), (8.6, 12)), line((15.4, 12), (22.5, 12)),
        body(round_form(12, 12, 4.5)),
    )
