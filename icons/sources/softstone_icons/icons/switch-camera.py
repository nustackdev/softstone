"""The camera, and where its lens is two arrows that change places. Upright: level ones have no room for a head."""
from softstone_icons.parts import *

LUCIDE = 'switch-camera'
CATEGORY = 'media'
TAGS = 'flip, front, back, swap'
STATUS = 'approved'


def upright(x, tip, foot, w=3.4):
    """an arrow that points up, w is half the width of its head. Solid in both states, white when filled. Drawn as one
    form, so the white between wing and shaft stays open"""
    side = [(w, tip + w, .7), (w - 1.41, tip + w + 1.41, .7), (1, tip + 3.83, .35), (1, foot, .7)]
    solid = dot(x, tip)
    solid.points = move([(0, tip, 1.2), *side, *((-a, b, bend) for a, b, bend in reversed(side))], x, 0)
    return solid


def draw():
    there, back = upright(8.4, 8.6, 17.2), upright(8.4, 8.6, 17.2)
    back.points = turn(back.points, 180, 12, 13.1)
    return Icon(body(mirror([(1.5, 21, 5), (1.5, 6, FIRM), (6.4, 6, 1.4), (8.6, 2.5, 1.8)])), there, back)
