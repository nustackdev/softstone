"""A folder with the two angle brackets of `file-code`."""
from softstone_icons.parts import *

LUCIDE = 'folder-code'
CATEGORY = 'files'
TAGS = 'source folder, repository, program, developer'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), line((10, 10.6), (7.4, 13.6, .9), (10, 16.6)),
                line((14, 10.6), (16.6, 13.6, .9), (14, 16.6)))
