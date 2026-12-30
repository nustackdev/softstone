"""The cursor of `text-cursor-input` on its own: a stem that splits at both ends."""
from softstone_icons.parts import *

LUCIDE = 'text-cursor'
CATEGORY = 'writing'
TAGS = 'caret, insert, i-beam, type'
STATUS = 'approved'


def draw():
    half = [(6.6, 2.4), (12, 2.4, 3.4), (12, 21.6, 3.4), (6.6, 21.6)]
    return Icon(line(*half, heavy=2.6), line(*[(24 - x, y, *b) for x, y, *b in half], heavy=2.6), sign=True)
