"""A folder with the three columns of `square-kanban`: middle, short, long."""
from softstone_icons.parts import *

LUCIDE = 'folder-kanban'
CATEGORY = 'files'
TAGS = 'board, tasks, project, columns'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), line((7.25, 10), (7.25, 15)),
                line((12, 10), (12, 13)), line((16.75, 10), (16.75, 17)))
