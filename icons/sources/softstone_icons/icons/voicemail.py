"""Two reels on one tape."""
from softstone_icons.parts import *

LUCIDE = 'voicemail'
CATEGORY = 'media'
TAGS = 'message, phone, answering machine, recording'
STATUS = 'approved'


def draw():
    return Icon(
        [line(*round_form(x, 12, 3.9), closed=True) for x in (5.9, 18.1)],
        line((5.9, 15.9), (18.1, 15.9), filled=((5.9, 15.5), (18.1, 15.5))), sign=True,
    )
