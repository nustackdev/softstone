"""A folder, and a branch over its lower left corner: a stem and two nodes, solid in both states.
It stays apart from `folder-git`, which has the commit inside."""
from softstone_icons.parts import *

LUCIDE = 'folder-git-2'
CATEGORY = 'files'
TAGS = 'repository, version, branch, source control'
STATUS = 'approved'


def draw():
    x, y = 3.6, 18.4
    return Icon(
        folder(seams=False), clear(box(-1, 8, 15.1, 27, 0, 4, 0, 0)),
        line((x, 12), (x, 22.6), ink=True), line((x, 13.4), (x, y, 3.6), (11, y), ink=True),
        dot(x, 12.1, 2.4, ink=True), dot(11, y, 2.4, ink=True),
    )
