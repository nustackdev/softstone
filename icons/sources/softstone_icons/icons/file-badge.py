"""A page, and a medal with its ribbon over the lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-badge'
CATEGORY = 'files'
TAGS = 'certificate, award, seal, licence'
STATUS = 'approved'


def draw():
    x = 5.7
    ribbon = dot(x, 20, ink=True)       # solid in both states: it is too small for a line round it
    ribbon.points = [(x - 2.6, 19, .3), (x + 2.6, 19, .3), (x + 3.4, 22.9, .5), (x, 21.6, .5), (x - 3.4, 22.9, .5)]
    return Icon(
        page(), clear(box(-1, 9.7, 11.8, 27, 0, 6, 0, 0)), ribbon,
        over(line(*round_form(x, 15.4, 3.1), closed=True, ink=True), gap=0),
    )
