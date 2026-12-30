"""The sleeve of a record, and the label of disc-2 on it."""
from softstone_icons.parts import *

LUCIDE = 'disc-album'
CATEGORY = 'media'
TAGS = 'record, vinyl, cover, sleeve, music'
STATUS = 'approved'


def draw():
    return Icon(square(), line(*round_form(12, 12, 5), closed=True), dot(12, 12))
