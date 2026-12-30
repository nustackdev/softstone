"""The sign for writing, in few strokes, and the A of softstone display."""
from softstone_icons.parts import *

LUCIDE = 'languages'
CATEGORY = 'writing'
TAGS = 'translate, translation, language, locale'
STATUS = 'approved'


def draw():
    parts = [
        line((7.4, 1.2), (7.4, 4.4)), line((1.3, 4.4), (13.7, 4.4)),
        line((11.7, 4.4), (10.2, 8.4, 2), (2.1, 15.8)), line((3.9, 8.8), (10.6, 15.6)),
        line((11.6, 22.3), (15.7, 11.4, 1), (17.7, 11.4, 1), (21.8, 22.3)),
        line((13.2, 19), (20.2, 19), filled=((13.2, 19.3), (20.2, 19.3))),
    ]
    for part in parts:
        part.more['heavy'] = 2.6
    return Icon(parts, sign=True)
