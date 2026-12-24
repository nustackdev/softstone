"""A letter with a check in the clear corner."""
from nuglyph.parts import *

LUCIDE = 'mail-check'
CATEGORY = 'people'
TAGS = 'sent, delivered, read'
STATUS = 'approved'


def draw():
    return Icon(envelope(11.4), badge('check'))
