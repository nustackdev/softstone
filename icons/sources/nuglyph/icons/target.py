"""A round target, open to the upper right, and an arrow that sticks in its middle. The white ring is wide when filled,
so the middle is one form with the arrow."""
from nuglyph.parts import *

LUCIDE = 'target'
CATEGORY = 'status'
TAGS = 'goal, aim, focus, objective'
STATUS = 'approved'


def rim(x, y, r, sides):
    """a wheel: many sides, with a bend from middle to middle"""
    far, half = r / math.cos(math.pi / sides), r * math.tan(math.pi / sides)
    return [turn([(x + far, y, half * .98)], 360 / sides * (k + .5), x, y)[0] for k in range(sides)]


def draw():
    x, y = 10.6, 13.4
    feather = dot(19, 5)        # a dot is solid in both states: the feather is too small for a white inside
    feather.points = [
        (16.4, 7.6, 1), (16.4, 4.6, 1.4), (19.6, 1.4, 1), (20.2, 3.8, .6), (22.6, 4.4, 1), (19.4, 7.6, 1.4)]
    return Icon(
        body(rim(x, y, 9.3, 20)),
        line(*rim(x, y, 4.4, 20), closed=True, filled=rim(x, y, 5.4, 20), heavy=4),
        opening(box(x - .9, y - 6.4, x + 6.4, y + .9, 0)),
        clear(box(x + 2, -1, 25, y - 2, 0)),
        dot(x, y, 1.6, ink=True),
        line((x, y), (18.1, 5.9), ink=True),
        feather,
    )
