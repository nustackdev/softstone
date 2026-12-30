"""A tall box with a small and a large cone. The large one stays a ring when filled."""
from softstone_icons.parts import *

LUCIDE = 'speaker'
CATEGORY = 'media'
TAGS = 'loudspeaker, audio, sound, music'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, FIRM)), dot(12, 6.3, 1.3), line(*round_form(12, 14.7, 3.2), closed=True),
    )
