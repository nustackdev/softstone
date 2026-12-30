"""A person who speaks, in two waves that open below."""
from softstone_icons.parts import *

LUCIDE = 'podcast'
CATEGORY = 'media'
TAGS = 'broadcast, audio, show, episode, listen'
STATUS = 'approved'


def draw():
    stem = dot(12, 19)              # solid, a white in it would be a slit
    stem.points = [(10.2, 15.4, 1.2), (13.8, 15.4, 1.2), (13.3, 22.7, 1), (10.7, 22.7, 1)]
    return Icon(
        [line(*round_form(12, 11.5, r), closed=True, heavy=2.4) for r in (9.5, 5.4)],
        clear([(12, 9), (21, 26), (3, 26)]),
        dot(12, 11.5, 2.1), stem,
    )
