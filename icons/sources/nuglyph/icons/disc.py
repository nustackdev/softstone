"""A record with an open hub, as wide as the hub of settings."""
from nuglyph.parts import *

LUCIDE = 'disc'
CATEGORY = 'media'
TAGS = 'record, vinyl, cd, dvd, album, music'
STATUS = 'draft'


def draw():
    return Icon(circle(), hole(round_form(12, 12, 3.6)))
