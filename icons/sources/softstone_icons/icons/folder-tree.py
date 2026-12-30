"""Two folders that hang on one trunk."""
from softstone_icons.parts import *

LUCIDE = 'folder-tree'
CATEGORY = 'files'
TAGS = 'directory tree, nested, hierarchy, structure'
STATUS = 'approved'


def draw():
    leaves = [body([(10, y, 2.2), (14.6, y, 1), (16.4, y + 2.1, 1), (22.5, y + 2.1, 2), (22.5, y + 9.2, 3.2),
                    (10, y + 9.2, 2.2)]) for y in (1.5, 13.3)]
    trunk = [(2.5, 1.5), (2.5, 18.9, 4.4), (7.6, 18.9)]
    return Icon(leaves, line(*trunk, heavy=2.4, filled=[(2.7, 1.5), (2.7, 18.7, 4.4), (7.6, 18.7)]),
                line((2.5, 7.1), (7.6, 7.1), heavy=2.4))
