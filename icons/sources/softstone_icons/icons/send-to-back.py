"""Two tiles that lie on a third. Only two short corners of it are seen."""
from softstone_icons.parts import *

LUCIDE = 'send-to-back'
CATEGORY = 'layout'
TAGS = 'arrange, order, backward, layer'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(6.5, 6.5, 17.5, 17.5, 2.4)),
        over(body(box(1.5, 1.5, 10.5, 10.5, 2.4)), body(box(13.5, 13.5, 22.5, 22.5, 2.4, 2.4, 3.6, 2.4))),
    )
