"""Three rows, and two checks that share their height."""
from softstone_icons.parts import *

LUCIDE = 'list-checks'
CATEGORY = 'signs'
TAGS = 'tasks, to do, done, checklist'
STATUS = 'approved'


def draw():
    rows = [line((13.5, y), (21.5, y)) for y in (5, 12, 19)]
    parts = check_mark(6, 6.9, 4) + check_mark(6, 16.9, 4) + rows
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
