"""Off: the pupil goes, the slash would leave crumbs of it."""
from nuglyph.parts import *

LUCIDE = 'eye-off'
CATEGORY = 'layout'
TAGS = 'hide, hidden, invisible, password'
STATUS = 'draft'


def draw():
    return Icon(eye(pupil=False), slash())
