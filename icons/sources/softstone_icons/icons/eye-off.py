"""As in lucide the white runs along one side of the slash only: one cut, and half an iris leans on it."""
from softstone_icons.parts import *

LUCIDE = 'eye-off'
CATEGORY = 'layout'
TAGS = 'hide, hidden, invisible, password'
STATUS = 'approved'


def draw():
    beside = [(0, 0), (24, 24), (26.2, 21.8), (2.2, -2.2)]
    other_half = [(9.1, 7.1), (15.4, 7.1), (16.9, 8.6), (16.9, 14.9)]     # a crumb when outlined
    return Icon(
        eye(pupil=False), dot(12, 12, 4.4), clear(beside), opening(other_half),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
