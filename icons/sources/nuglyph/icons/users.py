"""One person in front of another."""
from nuglyph.parts import *

LUCIDE = 'users'
CATEGORY = 'people'
TAGS = 'people, team, group, members'
STATUS = 'draft'


def draw():
    return Icon(users())
