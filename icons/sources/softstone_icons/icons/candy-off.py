"""Off: the slash runs between the two ends of the wrapper. The stripes go, they would run along it."""
from softstone_icons.parts import *

LUCIDE = 'candy-off'
CATEGORY = 'life'
TAGS = 'sugar free, no sweets, diet'
STATUS = 'approved'


def draw():
    def laid(points):
        return turn(points, -45)
    end = [(17.4, 12, .6), (23.3, 7, 1.6), (23.3, 17, 1.6)]
    ends = dot(19, 5), dot(5, 19)       # solid in both states: too small for a white inside
    ends[0].points, ends[1].points = laid(end), laid(turn(end, 180))
    return Icon(
        ends,
        over(body(laid(round_form(12, 12, 6.8, 6.2)))),
        slash(),
    )
