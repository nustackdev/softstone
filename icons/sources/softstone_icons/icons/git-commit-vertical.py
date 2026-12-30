"""The node of git-commit-horizontal, its line runs from top to bottom."""
from softstone_icons.parts import *

LUCIDE = 'git-commit-vertical'
CATEGORY = 'code'
TAGS = 'version, save, history, source control'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 1.5), (12, 8.6)), line((12, 15.4), (12, 22.5)),
        body(round_form(12, 12, 4.5)),
    )
