"""A track over a hill, down and round into a loop, on four posts."""
from softstone_icons.parts import *

LUCIDE = 'roller-coaster'
CATEGORY = 'things'
TAGS = 'amusement park, ride, fun, thrill'
STATUS = 'approved'
CURVE = 'the loop has to run round, with our curve the train would stop at every side'


def draw():
    r, ax, ay, bx, by = 4.5, 6.8, 6.8, 17.2, 7.6      # the hill turns round a, the loop round b
    lean = math.degrees(math.atan2(by - ay, bx - ax) - math.acos(2 * r / math.hypot(bx - ax, by - ay)))
    return Icon(
        line((2.3, 22.4), arc(ax, ay, r, 180, 360 + lean), arc(bx, by, r, 180 + lean, -105), heavy=2.4),
        [line((x, y), (x, 22.4), heavy=2) for x, y in ((6.9, 2.6), (12.1, 8.4), (17.2, 12.1))], sign=True,
    )
