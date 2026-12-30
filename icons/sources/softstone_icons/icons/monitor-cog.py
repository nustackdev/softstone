"""The monitor with an open corner for the gear of file-cog."""
from softstone_icons.parts import *

LUCIDE = 'monitor-cog'
CATEGORY = 'media'
TAGS = 'screen, desktop, settings, display, configure'
STATUS = 'approved'


def draw():
    x, y = 17.7, 6.2
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM, FIRM, 3, FIRM)),
        line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)),
        clear(box(11.1, 0, 25, 12.9, 0, 0, 0, 3)), gear, clear(round_form(x, y, 1.5)),
    )
