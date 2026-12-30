"""Three cubes that share their edges. Filled, the edges part them, and each shows the front edge of its lid."""
from softstone_icons.parts import *

LUCIDE = 'boxes'
CATEGORY = 'code'
TAGS = 'cubes, modules, stack, inventory'
STATUS = 'approved'
ALLOWED = {'thick': 'the three cubes meet in one point'}


def draw():
    w, s, r = 4.85, 5.9, 2.72  # the middles of the lines: half a cube, its upright edge, the rise of its slant
    parts, top = [], 2.02
    for x, y in ((12, top), (12 - w, top + r + s), (12 + w, top + r + s)):
        edge = [(x, y), (x + w, y + r), (x + w, y + r + s), (x, y + 2 * r + s), (x - w, y + r + s), (x - w, y + r)]
        front = x, y + 2 * r
        left, right = (4 if x <= 12 else 1.9), (4 if x >= 12 else 1.9)  # how far the edge of the lid runs when filled
        lid = [(x - left, front[1] - left * r / w), (x, front[1]), (x + right, front[1] - right * r / w)]
        parts += [
            body(grow([(*p, .8) for p in edge], LINE / 2)),
            line((x - w, y + r), front, (x + w, y + r), filled=lid),
            line(front, (x, y + 2 * r + s), filled=((12, 14.6), (12, 18.8))),
        ]
    low = top + 2 * r + s  # where all three meet
    return Icon(
        parts,
        seam((12 - w, low - r), (12, low), (12 + w, low - r)),
        seam((12, low - .3), (12, low + s), longer=(0, 2)),
    )
