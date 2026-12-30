"""The three columns of kanban in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-kanban'
CATEGORY = 'status'
TAGS = 'board, tasks, project, columns'
STATUS = 'approved'


def draw():
    return Icon(square(), line((7.25, 6.2), (7.25, 14.6)), line((12, 6.2), (12, 11)), line((16.75, 6.2), (16.75, 17.4)))
