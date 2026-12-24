"""An oval head on open shoulders."""
from nuglyph.parts import *

LUCIDE = 'user'
CATEGORY = 'people'
TAGS = 'person, account, profile, member'
STATUS = 'approved'


def draw():
    return Icon(person())
