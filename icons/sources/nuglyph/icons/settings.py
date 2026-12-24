"""Six calm teeth, six equal valleys with a short floor."""
from nuglyph.parts import *

LUCIDE = 'settings'
CATEGORY = 'layout'
TAGS = 'gear, options, preferences, configure'
STATUS = 'approved'


def draw():
    shape = []
    for k in range(6):
        shape += turn([(12 - 2.9, 1, (1.8, 1.7)), (12 + 2.9, 1, (1.7, 1.8))], 60 * k)
        shape += turn([(12 - .8, 4.8, .75), (12 + .8, 4.8, .75)], 60 * k + 30)
    return Icon(body(shape), hole(round_form(12, 12, 3.6)))
