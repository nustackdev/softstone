"""The chevrons of code, with a slash between them."""
from softstone_icons.parts import *

LUCIDE = 'code-xml'
CATEGORY = 'code'
TAGS = 'html, tag, markup, source, developer'
STATUS = 'approved'


def draw():
    return Icon(
        chevron(180, 4.3, 12, 5.2, 11, 2.3), chevron(0, 19.7, 12, 5.2, 11, 2.3),
        line((14.6, 3.4), (9.4, 20.6)), sign=True,
    )
