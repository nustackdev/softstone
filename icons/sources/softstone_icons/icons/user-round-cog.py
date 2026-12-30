"""A round head, and an arch that comes down round the gear of `user-cog`."""
from softstone_icons.parts import *

LUCIDE = 'user-round-cog'
CATEGORY = 'people'
TAGS = 'account settings, manage user, role'
STATUS = 'approved'


def bust():
    """a round body beside a tool: the arch comes down round the tool"""
    return [body([(2.2, 13.2, (7.6, 4.6)), (9.9, 13.2, (2.9, 6.2)), (10.9, 22.8, 1.5), (1, 22.8, 1.5)]),
            opening([(3.4, 20.1), (16, 20.1), (16, 25), (2.7, 25)]), opening(box(6, 17.6, 16, 25, 0))]


def draw():
    x, y = 17.9, 17.8
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(head(7.6, 6.5, 4.9, 4.9), bust(), gear, clear(round_form(x, y, 1.5)))
