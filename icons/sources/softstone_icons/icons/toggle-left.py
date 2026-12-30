"""A pill with its knob on the left: off. It stays hollow when filled, only the knob gets solid."""
from softstone_icons.parts import *

LUCIDE = 'toggle-left'
CATEGORY = 'signs'
TAGS = 'switch, off, disabled, setting'
STATUS = 'approved'


def draw():
    return Icon(line(*box(2, 6, 22, 18, 6), closed=True), body(round_form(8, 12, 3.4)))
