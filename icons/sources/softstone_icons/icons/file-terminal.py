"""A page with a prompt: a chevron and the line that waits."""
from softstone_icons.parts import *

LUCIDE = 'file-terminal'
CATEGORY = 'files'
TAGS = 'shell, console, command line, script'
STATUS = 'approved'


def draw():
    return Icon(page(), line((7.6, 11.8), (10.6, 15, .9), (7.6, 18.2)), line((12.6, 18), (16.8, 18)))
