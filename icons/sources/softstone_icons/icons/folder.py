"""A tab, one big bend, and a white line under the tab when filled."""
from softstone_icons.parts import *

LUCIDE = 'folder'
CATEGORY = 'files'
TAGS = 'directory, project, group'
STATUS = 'approved'


def draw():
    return Icon(folder())
