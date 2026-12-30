"""Four waves that grow to the right, each wave one bend."""
from softstone_icons.parts import *

LUCIDE = 'nfc'
CATEGORY = 'code'
TAGS = 'contactless, tap, pay, near field, wireless'
STATUS = 'approved'


def draw():
    waves = (4.6, 7.6, 3.7, 4.2), (8.4, 12.6, 5.7, 6.4), (12.2, 17.6, 7.7, 8.6), (16, 22.6, 9.7, 10.8)
    return Icon([line((x, 12 - h), (far, 12, bend), (x, 12 + h), heavy=2.4) for x, far, h, bend in waves], sign=True)
