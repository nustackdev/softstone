"""A folder with a commit as its mark: one node on a long line. Filled, the node is
solid: a ring on a line is an eye."""
from softstone_icons.parts import *

LUCIDE = 'folder-git'
CATEGORY = 'files'
TAGS = 'repository, version, commit, source control'
STATUS = 'approved'


def draw():
    return Icon(
        folder(seams=False), line((5.2, 13.6), (9.6, 13.6)), line((14.4, 13.6), (18.8, 13.6)),
        hole(round_form(12, 13.6, 3.2)),
    )
