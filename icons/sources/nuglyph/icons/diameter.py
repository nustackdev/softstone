"""A round form and the line across it, from node to node."""
from nuglyph.parts import *

LUCIDE = 'diameter'
CATEGORY = 'things'
TAGS = 'circle, width, size, geometry, measure'
STATUS = 'draft'


def draw():
    nodes = [round_form(at, at, 3.6) for at in (4.65, 19.35)]
    return Icon(
        line(*round_form(12, 12, 9.3), closed=True), line((4.65, 4.65), (19.35, 19.35)),
        [[clear(n), body(n)] for n in nodes],
    )
