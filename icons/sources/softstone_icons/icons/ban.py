"""A ring and a bar across it, falling to the right. You look through it, as through the road sign."""
from softstone_icons.parts import *

LUCIDE = 'ban'
CATEGORY = 'status'
TAGS = 'forbidden, block, not allowed, stop'
STATUS = 'approved'


def draw():
    far = 9.5 * REACH / math.sqrt(2)
    return Icon(
        line(*round_form(12, 12, 9.5), closed=True),
        line((12 - far, 12 - far), (12 + far, 12 + far)),
        sign=True,
    )
