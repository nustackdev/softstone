"""A record: a hub, and light on its grooves at two sides, each one bend laid into a slant."""
from nuglyph.parts import *

LUCIDE = 'disc-3'
CATEGORY = 'media'
TAGS = 'music, vinyl, album, record, dj'
STATUS = 'draft'


def draw():
    light = turn([(8.4, 7.4), (12, 4.8, 4.2), (15.6, 7.4)], -45)
    return Icon(
        body(round_form(12, 12, 10.5)),
        line(*light), line(*turn(light, 180)),
        dot(12, 12, 2.4),
    )
