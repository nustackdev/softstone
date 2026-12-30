"""A page, and a cube of boxes over its lower left corner. Filled, its white lines stop short of the edge."""
from softstone_icons.parts import *

LUCIDE = 'file-box'
CATEGORY = 'files'
TAGS = '3d model, package, module, object'
STATUS = 'approved'


def draw():
    x, y, w, s, r = 6.7, 11.9, 4.6, 4.9, 2.55    # top of its line, half its width, its edge, its slant
    edge = [(x, y), (x + w, y + r), (x + w, y + r + s), (x, y + 2 * r + s), (x - w, y + r + s), (x - w, y + r)]
    front, k = y + 2 * r, .82       # k: how far the edge of the lid runs when filled
    cube = body(grow([(*p, .8) for p in edge], LINE / 2))
    return Icon(
        page(), clear(box(-1, y + r - 2, x, 27, 0)), clear(box(-1, 18, x + w + 2.6, 27, 0)), over(cube),
        line((x - w, y + r), (x, front), (x + w, y + r),
             filled=((x - k * w, front - k * r), (x, front), (x + k * w, front - k * r))),
        line((x, front), (x, front + s), filled=((x, front), (x, front + s - .9))),
    )
