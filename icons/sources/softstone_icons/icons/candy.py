"""A round sweet with two stripes in a wrapper twisted at both ends."""
from softstone_icons.parts import *

LUCIDE = 'candy'
CATEGORY = 'life'
TAGS = 'sweet, sugar, treat, halloween, bonbon'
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
        line(*laid([(10, 6), (10, 18)])), line(*laid([(14, 6), (14, 18)])),
    )
