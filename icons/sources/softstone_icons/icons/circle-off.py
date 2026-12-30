"""Off: a round body, struck through past its edge. `ban` stays inside its ring."""
from softstone_icons.parts import *

LUCIDE = 'circle-off'
CATEGORY = 'status'
TAGS = 'none, disabled, empty, cancel'
STATUS = 'approved'


def draw():
    return Icon(
        circle(),
        clear(box(0, 0, 8.3, 8.3, 0)), clear(box(15.7, 15.7, 24, 24, 0)),  # square ends beside the slash
        slash(),
    )
