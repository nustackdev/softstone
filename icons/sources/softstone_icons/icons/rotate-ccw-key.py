"""The arrow of rotate-ccw round a small key that points up."""
from softstone_icons.parts import *

LUCIDE = 'rotate-ccw-key'
CATEGORY = 'arrows'
TAGS = 'reset password, renew key, rotate secret, credentials'
STATUS = 'approved'
CURVE = 'the arrow turns, a squircle stops it'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner'}


def draw():
    return Icon(
        turning(180), line(*round_form(12.6, 14.8, 2.4), closed=True, heavy=2.2),
        line((12.6, 12.6), (12.6, 6.4), heavy=2.2), line((12.6, 8.5), (16, 8.5), heavy=2.2), sign=True,
    )
