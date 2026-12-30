"""A line that steps down, and a short one beside its upper end."""
from softstone_icons.parts import *

LUCIDE = 'option'
CATEGORY = 'code'
TAGS = 'alt, key, shortcut, keyboard, mac'
STATUS = 'approved'


def draw():
    return Icon(line((2.2, 4.5), (8.4, 4.5, 2), (15.6, 19.5, 2), (21.8, 19.5)), line((14.6, 4.5), (21.8, 4.5)),
                sign=True)
