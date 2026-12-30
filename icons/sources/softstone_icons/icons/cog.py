"""A thin wheel with ten fine teeth and a small hub. When filled the hub stays dark in a white ring, a little larger."""
from softstone_icons.parts import *

LUCIDE = 'cog'
CATEGORY = 'layout'
TAGS = 'gear, machine, mechanics, preferences'
STATUS = 'approved'


def rim(x, y, r, sides):
    """a wheel: many sides, with a bend from middle to middle"""
    far, half = r / math.cos(math.pi / sides), r * math.tan(math.pi / sides)
    return [turn([(x + far, y, half * .98)], 360 / sides * (k + .5), x, y)[0] for k in range(sides)]


def draw():
    return Icon(
        [line(*turn([(12, 1), (12, 4.6)], 36 * k), ink=True, heavy=2.6) for k in range(10)],
        body(rim(12, 12, 8.4, 20)),
        line(*rim(12, 12, 2.4, 10), closed=True, filled=rim(12, 12, 3.1, 10)),
    )
