"""Lying down: a bow, a straight shaft, two teeth."""
from softstone_icons.parts import *

LUCIDE = 'key'
CATEGORY = 'code'
TAGS = 'password, access, secret, login'
STATUS = 'approved'


def draw():
    return Icon(
        line(*round_form(6.9, 12, 4.9, 5.5), closed=True),
        line((11.8, 12), (21.6, 12, 1.4), (21.6, 17.8)),
        line((17, 12), (17, 16.6)),
        sign=True,
    )
