"""One line that runs up and down, high in the middle."""
from softstone_icons.parts import *

LUCIDE = 'audio-waveform'
CATEGORY = 'media'
TAGS = 'sound, voice, signal, recording, music'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 12.5), (4, 12.5, 2), (4, 5, 2), (8, 5, 2), (8, 21.5, 2), (12, 21.5, 2), (12, 2.5, 2), (16, 2.5, 2),
             (16, 19, 2), (20, 19, 2), (20, 11.5, 2), (23, 11.5), heavy=2.4),
        sign=True,
    )
