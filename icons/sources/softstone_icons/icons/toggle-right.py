"""A pill with its knob on the right: on. Solid with a white knob when filled."""
from softstone_icons.parts import *

LUCIDE = 'toggle-right'
CATEGORY = 'signs'
TAGS = 'switch, on, enabled, setting'
STATUS = 'approved'


def draw():
    return Icon(body(box(1, 5, 23, 19, 7)), hole(round_form(16, 12, 3.4)))
