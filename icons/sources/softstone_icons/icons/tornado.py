"""Five level lines, each shorter, that sway on their way down."""
from softstone_icons.parts import *

LUCIDE = 'tornado'
CATEGORY = 'things'
TAGS = 'storm, hurricane, twister, weather, whirlwind'
STATUS = 'approved'


def draw():
    rows = (2.2, 21.8, 3), (5, 18.6, 7.5), (8.8, 20, 12), (9.6, 16.6, 16.5), (8.4, 12.4, 21)
    return Icon([line((a, y), (b, y), heavy=2.6) for a, b, y in rows], sign=True)
