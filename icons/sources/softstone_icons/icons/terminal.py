"""A prompt and a cursor."""
from softstone_icons.parts import *

LUCIDE = 'terminal'
CATEGORY = 'code'
TAGS = 'console, shell, command line, prompt'
STATUS = 'approved'


def draw():
    return Icon(line((3, 3.2), (10.8, 11, 2.8), (3, 18.8)), line((12.2, 19), (21.4, 19)), sign=True)
