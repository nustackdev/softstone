"""The two larger waves of wifi, a little higher, and the arrows of calendar-sync. The dot and the small wave would be
crumbs beside the arrows."""
from softstone_icons.parts import *

LUCIDE = 'wifi-sync'
CATEGORY = 'code'
TAGS = 'refresh network, reconnect, wireless, update'
STATUS = 'approved'
CURVE = 'the arrows turn, a squircle stops them'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner, as in refresh-cw',
           'thin': 'the arrow is 2, the check holds it to the 2.4 of the wave whose cleared end lay there'}


def draw():
    x, y, r, wing = 16.9, 16.9, 4.9, 3.9
    tip = x + r, y - r * (math.sqrt(2) - 1)     # on the tangent of the end of the arc
    half = [line(arc(x, y, r, 195, 315), (tip[0] - .2, tip[1] - .2)),
            line((tip[0], tip[1] - wing), (*tip, .8), (tip[0] - wing, tip[1]))]
    return Icon(
        line((4.2, 11.9), (12, 6.6, 9.4), (19.8, 11.9), heavy=2.4),
        clear([(17.5, 3.6), (27, 3.6), (27, 14), (12.9, 14), (12.9, 12.6)]),
        line((1.5, 8), (12, 1.3, 12.3), (22.5, 8), filled=((1.7, 8.1), (12, 1.5, 12.1), (22.3, 8.1)), heavy=2.4),
        half, [line(*turn(p.points, 180, x, y)) for p in half],
    )
