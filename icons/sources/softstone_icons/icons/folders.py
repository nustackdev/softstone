"""A folder in front, and the edge of one behind it. Filled without the white line of folder: the two
are parted already."""
from softstone_icons.parts import *

LUCIDE = 'folders'
CATEGORY = 'files'
TAGS = 'directories, projects, several, group'
STATUS = 'approved'


def draw():
    return Icon(
        body([(5.5, 2.5, 3.4), (11.6, 2.5, 1.4), (13.9, 5.2, 1.4), (22.5, 5.2, 2.6),
              (22.5, 17.5, 6), (5.5, 17.5, 3.4)]),
        line((2.5, 7.6), (2.5, 20.5, 5.6), (17, 20.5)),
    )
