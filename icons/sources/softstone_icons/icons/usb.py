"""The trident on the diagonal: a round foot, an arrow head, and two arms that end in a dot and a square. The ends are
solid in both states, a ring of that size has no middle."""
from softstone_icons.parts import *

LUCIDE = 'usb'
CATEGORY = 'code'
TAGS = 'port, connector, stick, cable, device'
STATUS = 'approved'


def draw():
    def slant(points):
        return move(turn(points, 45), -.28, 0)
    foot, node, tile, tip = ends = [dot(12, 12, ink=True) for _ in range(4)]
    foot.points, node.points = slant(round_form(12, 23.4, 2.4)), slant(round_form(6.8, 8.8, 2.2))
    tile.points = slant(box(15.1, 3, 19.3, 7.2, .8))
    tip.points = slant([(12, -3.6, 1.6), (16, 2.6, 1.7), (8, 2.6, 1.7)])
    return Icon(
        line(*slant([(12, 23), (12, 1)]), heavy=2.4),
        line(*slant([(12, 20), (6.8, 14.8, 2.2), (6.8, 10)]), heavy=2.4),
        line(*slant([(12, 16), (17.2, 10.8, 2.2), (17.2, 5)]), heavy=2.4), ends, sign=True,
    )
