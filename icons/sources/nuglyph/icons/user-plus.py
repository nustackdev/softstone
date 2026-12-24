"""Badge; the head comes after it, so the clear corner does not touch it."""
from nuglyph.parts import *

LUCIDE = 'user-plus'
CATEGORY = 'people'
TAGS = 'invite, add person, new member'
STATUS = 'draft'


def draw():
    return Icon(shoulders(), feet(), badge('plus', top=11), head())
