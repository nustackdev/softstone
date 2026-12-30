"""The pump of fuel, a bolt where the window was."""
from softstone_icons.parts import *

LUCIDE = 'ev-charger'
CATEGORY = 'things'
TAGS = 'electric vehicle, charging station, power, plug'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 12.6), (15.9, 12.6, 1.4), (17.4, 14.1, .7), (17.4, 18, 2.1), (21.9, 18, 2.1), (21.9, 8.4, 2),
             (17.7, 3.8), ink=True),
        body(box(2.4, 1.5, 14, 22.5, FIRM, 3, 0, 0)), line((1, 21.6), (15.4, 21.6), ink=True),
        line((9.6, 6.4), (6.8, 11.2, .7), (9.6, 11.2, .7), (6.8, 16)),
    )
