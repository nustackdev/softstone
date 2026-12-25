"""A record with a label round its hub. The label stays a ring when filled."""
from nuglyph.parts import *

LUCIDE = 'disc-2'
CATEGORY = 'media'
TAGS = 'record, vinyl, cd, dvd, album, music'
STATUS = 'draft'


def draw():
    return Icon(circle(), line(*round_form(12, 12, 5), closed=True), dot(12, 12))
