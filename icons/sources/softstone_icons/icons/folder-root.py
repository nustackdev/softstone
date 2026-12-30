"""A folder with one node that stands on its lower edge."""
from softstone_icons.parts import *

LUCIDE = 'folder-root'
CATEGORY = 'files'
TAGS = 'top folder, base, start, main directory'
STATUS = 'approved'


def draw():
    return Icon(folder(seams=False), line((12, 15.6), (12, 20)), hole(round_form(12, 13.1, 3.4)))
