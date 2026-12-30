"""One long free line in two swings and a loop."""
from softstone_icons.parts import *

LUCIDE = 'line-squiggle'
CATEGORY = 'layout'
TAGS = 'draw, scribble, freehand, doodle'
STATUS = 'approved'
CURVE = 'a loose line swings and loops, with our curve the loop is a tile'


def draw():
    a, b, c, d = (5.7, 5, 2.6), (5.6, 15.8, 3.4), (17.2, 6.7, 4.3), (16.2, 18.4, 3)      # the turns: x, y and radius

    def leave(p, q, reach, side):
        """the angle at which the line leaves the turn p on its way to q"""
        far = math.dist(p[:2], q[:2])
        return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]) + side * math.acos(reach / far))

    one, two, three = leave(a, b, a[2] + b[2], -1), leave(b, c, b[2] + c[2], 1), leave(c, d, c[2] - d[2], -1)
    x, y = (d[0] + d[2] * math.cos(math.radians(-75)), d[1] + d[2] * math.sin(math.radians(-75)))
    return Icon(
        line(arc(*a, -120, one), arc(*b, one + 180, two), arc(*c, two + 180, three + 360), arc(*d, three, 285),
             (x + 5.2, y + 5.2 * math.tan(math.radians(15))), heavy=2.4), sign=True)
