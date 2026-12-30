"""A keyboard of an instrument: a slider and a button above, three black keys below."""
from softstone_icons.parts import *

LUCIDE = 'keyboard-music'
CATEGORY = 'media'
TAGS = 'piano, midi, synth, instrument, keys'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)), line((1.5, 11.1), (22.5, 11.1), filled=((1.5, 11.4), (22.5, 11.4))),
        line((6, 7.5), (11, 7.5)), line((15.5, 7.5), (18, 7.5)),
        [line((x, 11.1), (x, 16.2)) for x in (7.5, 12, 16.5)],
    )
