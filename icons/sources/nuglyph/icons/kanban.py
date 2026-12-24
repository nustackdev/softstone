"""Three columns that hang from one height, solid when filled: middle, short, long."""
from nuglyph.parts import *

LUCIDE = 'kanban'
CATEGORY = 'layout'
TAGS = 'board, tasks, columns, project'
STATUS = 'approved'


def draw():
    w = 17 / 3
    return Icon([body(box(x, 1.5, x + w, low, 1.6, 1.6, 2.8, 1.6))
                 for x, low in ((1.5, 16), (3.5 + w, 11), (22.5 - w, 22.5))])
