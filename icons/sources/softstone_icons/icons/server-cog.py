"""The two units of server, and the gear of file-cog over the lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'server-cog'
CATEGORY = 'code'
TAGS = 'settings, configure, host, manage'
STATUS = 'approved'


def draw():
    x, y = 5.9, 17.8
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(
        body(box(1.5, 1.5, 22.5, 11, 3.6, 3.6, 2.4, 2.4)),
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(6.4, 6.25, 1.2),
        clear(box(-1, 11.2, 12.5, 27, 0)), gear, clear(round_form(x, y, 1.5)),
    )
