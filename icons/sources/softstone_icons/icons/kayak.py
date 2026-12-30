"""A slim boat and its paddle, crossed."""
from softstone_icons.parts import *

LUCIDE = 'kayak'
CATEGORY = 'things'
TAGS = 'canoe, paddle, river, water sport'
STATUS = 'approved'


def draw():
    def slant(points):
        return turn(move(points, 12, 12), 45)
    blades = [dot(12, 12, ink=True) for _ in 'ab']
    for blade, side in zip(blades, (0, 180)):
        blade.points = turn(slant(box(-13.4, -2.6, -8, 2.6, 2.4, 1.6, 1.6, 2.4)), side)
    return Icon(
        body(slant([(0, -16.4, 4.6), (6.3, 0, 11), (0, 16.4, 4.6), (-6.3, 0, 11)])),
        over(line(*slant([(-10, 0), (10, 0)]))), blades,
    )
