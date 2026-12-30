"""Three columns, and the gear of settings over the lower right corner. The left column stays whole."""
from softstone_icons.parts import *

LUCIDE = 'columns-3-cog'
CATEGORY = 'layout'
TAGS = 'options, configure, board, view'
STATUS = 'approved'
ALLOWED = {'silhouette': 'the line beside the empty corner is white when filled, as between all columns'}


def draw():
    sheet = [(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 10.8), (9.5, 10.8), (9.5, 22.5, 2), (1.5, 22.5, FIRM)]
    x, y = 17.9, 17.8
    gear = dot(x, y, ink=True)      # solid in both states: a line inside it would leave no hub
    gear.points = []
    for k in range(6):
        gear.points += turn([(x - 1.35, y - 4.9, .8), (x + 1.35, y - 4.9, .8)], 60 * k, x, y)
        gear.points += turn([(x - .4, y - 3.5, .35), (x + .4, y - 3.5, .35)], 60 * k + 30, x, y)
    return Icon(
        body(sheet, white=grow(box(1.5, 1.5, 22.5, 22.5, FIRM), -LINE)),
        line((8.5, 2.5), (8.5, 21.5)),
        line((15.5, 2.5), (15.5, 10.8)),
        gear,
        clear(round_form(x, y, 1.5)),
    )
