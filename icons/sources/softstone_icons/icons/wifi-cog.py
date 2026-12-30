"""The waves of wifi, a little higher. The largest is whole, the others make room for the gear of user-cog. No dot,
as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'wifi-cog'
CATEGORY = 'code'
TAGS = 'wireless settings, network, configure'
STATUS = 'approved'


def draw():
    x, y = 17.9, 17.8
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(
        line((7.6, 15.2), (12, 12, 5.4), (16.4, 15.2), heavy=2.4),
        clear([(10.0, 9.6), (27, 9.6), (27, 16.6), (12.6, 16.6)]),
        line((4.2, 11.9), (12, 6.6, 9.4), (19.8, 11.9), heavy=2.4),
        clear([(19.1, 3.6), (27, 3.6), (27, 14), (14.5, 14), (14.5, 12.6)]),
        line((1.5, 8), (12, 1.3, 12.3), (22.5, 8), filled=((1.7, 8.1), (12, 1.5, 12.1), (22.3, 8.1)), heavy=2.4),
        gear, clear(round_form(x, y, 1.5)),
    )
