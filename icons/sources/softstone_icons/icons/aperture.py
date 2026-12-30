"""Six blades of a shutter around an open middle."""
from softstone_icons.parts import *

LUCIDE = 'aperture'
CATEGORY = 'things'
TAGS = 'camera, photo, shutter, lens, iris'
STATUS = 'approved'
ALLOWED = {'white': 'two blades end narrow where they meet the rim'}


def draw():
    far = 4 / math.cos(math.radians(30))
    blade = [(12 - far / 2, 8), (22, 8)]
    middle = [turn([(12 + far + 1.15, 12, .6)], 60 * k)[0] for k in range(6)]
    return Icon(circle(), [line(*turn(blade, 60 * k)) for k in range(6)], hole(middle))
