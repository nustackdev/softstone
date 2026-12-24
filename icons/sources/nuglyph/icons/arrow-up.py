"""The arrow, turned up."""
from nuglyph.parts import *

LUCIDE = 'arrow-up'
CATEGORY = 'arrows'
TAGS = 'send, top, raise'
STATUS = 'draft'


def draw():
    return Icon(arrow(270), sign=True)
