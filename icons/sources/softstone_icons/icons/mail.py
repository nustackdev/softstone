"""A letter that both lower bends hold."""
from softstone_icons.parts import *

LUCIDE = 'mail'
CATEGORY = 'people'
TAGS = 'email, letter, message, inbox'
STATUS = 'approved'


def draw():
    return Icon(envelope())
