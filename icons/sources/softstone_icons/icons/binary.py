"""The 0 and the 1 of softstone display, twice, as one block."""
from softstone_icons.parts import *

LUCIDE = 'binary'
CATEGORY = 'code'
TAGS = 'bits, zero, one, data, machine'
STATUS = 'approved'


def draw():
    def zero(x, top):
        return line(*round_form(x + 3.4, top + 5, 2.4, 4), closed=True, heavy=2.5)

    def one(x, top):
        stem, flag = [(x + 3.8, top), (x + 3.8, top + 10)], [(x + .5, top + 3.5), (x + 3.7, top + 1.6)]
        return [line(*stem, heavy=2.5), line(*flag, heavy=2.5)]
    return Icon(zero(5, 1.3), one(14.2, 1.3), one(5, 12.8), zero(12.2, 12.8), sign=True)
