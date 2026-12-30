"""One wire that turns three times."""
from softstone_icons.parts import *

LUCIDE = 'paperclip'
CATEGORY = 'writing'
TAGS = 'attach, attachment, file, clip'
STATUS = 'approved'


def draw():
    wire = [(6, -4.6), (6, 10, (7, 6)), (-6, 10, (6, 7)), (-6, -10, (5, 4)), (2, -10, (4, 5)),
            (2, 5.4, (2.6, 2)), (-2, 5.4, (2, 2.6)), (-2, -5)]
    return Icon(line(*turn(move(wire, 12.5, 11.9), 45), heavy=2.4), sign=True)
