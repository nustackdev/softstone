"""A calendar, and the gear of `file-cog` in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'calendar-cog'
CATEGORY = 'people'
TAGS = 'calendar settings, configuration, options'
STATUS = 'approved'


def draw():
    x, y = 17.9, 17.8
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(month(), clear(box(11.3, 9, 27, 27, 0)), gear, clear(round_form(x, y, 1.5)))
