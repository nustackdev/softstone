"""Two whole finger rings and two blades that cross."""
from softstone_icons.parts import *

LUCIDE = 'scissors'
CATEGORY = 'things'
TAGS = 'cut, trim, clip, snip'
STATUS = 'approved'


def draw():
    r = 3.2
    edge = r * REACH / math.sqrt(2)
    return Icon(
        [line(*round_form(5.2, y, r), closed=True, heavy=2.5) for y in (5.2, 18.8)],
        line((5.2 + edge, 5.2 + edge), (21.2, 21.2)),
        line((5.2 + edge, 18.8 - edge), (21.2, 2.8)),
        sign=True,
    )
