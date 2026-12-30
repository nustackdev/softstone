"""Two arches and one ridge in the middle, all leaning to the left as they run down. A gap breaks the outer arch."""
from softstone_icons.parts import *

LUCIDE = 'fingerprint-pattern'
CATEGORY = 'code'
TAGS = 'touch id, identity, biometric, login'
STATUS = 'approved'


def draw():
    outer = line((2.25, 14.8), (2.25, 2.2, 9.7), (21.75, 2.2, 9.7), (21.75, 14, 4), (20.9, 19), heavy=2.4)
    gap = [(18.3, 6.3), (22.6, 2.7), (24.5, 7), (19.3, 8.1)]        # square to the arch at both ends
    arch = line((4.8, 20), (6.9, 14.6, 4), (6.9, 7, 5), (17.2, 7, 5), (17.2, 14.6, 4), (15.2, 21.8), heavy=2.4)
    core = line((12.6, 11), (12.6, 15.6, 4), (10.2, 22.4), heavy=2.4)
    return Icon(outer, clear(gap), arch, core, sign=True)
