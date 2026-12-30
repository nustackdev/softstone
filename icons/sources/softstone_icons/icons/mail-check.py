"""A letter with a check in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'mail-check'
CATEGORY = 'people'
TAGS = 'sent, delivered, read'
STATUS = 'approved'


def draw():
    return Icon(envelope(12.4), badge('check', top=14))
