"""An arrow to the left, low and wide. Its long line falls in one sweep to a short foot, `corner-up-left` is tall."""
from softstone_icons.parts import *

LUCIDE = 'reply'
CATEGORY = 'people'
TAGS = 'answer, respond, email back'
STATUS = 'approved'


def draw():
    return Icon(
        line((21.5, 19), (21.5, 11.5, (7, 10.5)), (3.3, 11.5)),
        line((8.2, 5.8), (2.5, 11.5, 2.4), (8.2, 17.2)),
        sign=True,
    )
