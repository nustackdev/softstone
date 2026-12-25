"""Off: power struck through. The lower half of the ring leans on the slash, the white runs along its upper side only.
Of the line the upper half stays."""
from nuglyph.parts import *

LUCIDE = 'power-off'
CATEGORY = 'code'
TAGS = 'shut down, off, disabled, no power'
STATUS = 'draft'


def draw():
    return Icon(
        line(*round_form(12, 12.8, 9.4, 9.2), closed=True, heavy=2.4), clear([(12, 12), (19.6, 1), (4.4, 1)]),
        line((12, 1.4), (12, 6.6), heavy=2.4), clear(box(19, 15.8, 24, 19, 0)),
        clear([(0, 0), (24, 24), (26, 22), (2, -2)]),
        line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True,
    )
