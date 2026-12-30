"""The folder with the line of its front leaf. Filled, the line stops before the edges: that parts it from `folder`."""
from softstone_icons.parts import *

LUCIDE = 'folder-closed'
CATEGORY = 'files'
TAGS = 'directory, shut, project'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), line((1.5, 11.5), (22.5, 11.5), hinge=(2.6, 2.6)))
