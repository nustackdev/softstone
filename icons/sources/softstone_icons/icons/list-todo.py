"""Three rows, an open box and a check, each in the middle of its row."""
from softstone_icons.parts import *

LUCIDE = 'list-todo'
CATEGORY = 'signs'
TAGS = 'tasks, checklist, open, done'
STATUS = 'approved'


def draw():
    rows = [line((12.2, y), (22.2, y)) for y in (5, 12, 19)]
    parts = check_mark(5.4, 18.9, 3.6) + rows
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(body(box(1.6, 1.2, 9.2, 8.8, 1.7, 1.7, 2.8, 1.7)), parts, sign=True)
