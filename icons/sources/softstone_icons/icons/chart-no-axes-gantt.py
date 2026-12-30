"""Three bars, each with its own start and end."""
from softstone_icons.parts import *

LUCIDE = 'chart-no-axes-gantt'
CATEGORY = 'media'
TAGS = 'timeline, plan, schedule, project, roadmap'
STATUS = 'approved'


def draw():
    return Icon([line((l, y), (r, y)) for y, l, r in ((5, 4.8, 19.2), (12, 2, 14.4), (19, 12, 22))], sign=True)
