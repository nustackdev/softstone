"""Two tracks, each with a round knob at the other end."""
from softstone_icons.parts import *

LUCIDE = 'settings-2'
CATEGORY = 'layout'
TAGS = 'switches, options, controls, preferences'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(6.2, 6.5, 4.4)),
        line((9.6, 6.5), (22, 6.5), ink=True),
        body(round_form(17.8, 17.5, 4.4)),
        line((2, 17.5), (14.4, 17.5), ink=True),
    )
