"""The white between letters.

White belongs to a side, not to a letter: b has the stem of n on its left and the bend of o on its right, so it gets
the white of both. The more white a shape brings itself, the less it gets here. A stem brings none, a slant a lot.

nn, no and oo were set first, the other sides follow them, and what no side can solve is kerned. If many pairs of one
letter need kerning, its sides are wrong.

All numbers are units of the drawing: 72 to the x-height. Figures and signs keep their white next to their drawings.

The numbers are for Bold. In a lighter weight they grow, in Black they shrink, all by the share in measures.py. That
fits stems and rounds. A slant has so little white of its own that a share of it changes nothing, and two arms side by
side would soon touch: they say with Ends what they get in Regular and in Black.
"""
from .measures import Ends

# ---------- the kinds of sides
STEM = 8.9  # an upright stroke: n on its left, d on its right
SHOULDER = 8.1  # where the arch of n comes down: its round corner brings a little white
BEND = 6.3  # a bowl or a round: b on its right, o
OPEN = 5  # the mouth of e and s
ARM = 3  # a level stroke that stands out alone, with white under or over it: r on its right, t and f on their left
SLANT = Ends(1.8, regular=3.1, black=.9)  # v w x

# Capitals hold more white inside, so they get a little more outside. HH, HO and OO were set first.
CAP_STEM = 9.8
CAP_BEND = 7
CAP_SLANT = Ends(2, regular=3.3, black=1)

WORD = 31.5  # the space between words: a little more than the white inside n

# ---------- white left and right of every letter
SIDES = {
    # shoulders
    'n h m': (STEM, SHOULDER),
    'u y': (SHOULDER, STEM),
    # bowls
    'a d g q': (BEND, STEM),
    'b p': (STEM, BEND),
    # rounds
    'o': (BEND, BEND),
    'c': (BEND, 4.4),
    'e': (BEND, OPEN),
    's': (5.2, OPEN),
    # stems and arms
    'i': (STEM, STEM),
    'l': (STEM, 1.6),  # the foot is low and leaves all the white above it
    'j': (Ends(14.5, regular=17, black=14.2), STEM),  # more left: the tail hangs under the letter before it
    'r': (STEM, ARM),
    't': (ARM, 4.2),
    'f': (ARM, 4),
    # slants
    'v w x': (SLANT, SLANT),
    'z': (4.2, 4.2),  # level strokes close it above and below
    'k': (STEM, Ends(.6, regular=1.7, black=0)),

    # capitals: stems and arms
    'H I M N': (CAP_STEM, CAP_STEM),
    'E': (CAP_STEM, 4),
    'F': (CAP_STEM, Ends(3, regular=3.5, black=3.2)),
    'L': (CAP_STEM, 2.4),
    'T': (Ends(2.8, regular=3.3, black=3.2), Ends(2.8, regular=3.3, black=3.2)),
    # bends
    'U': (9, CAP_STEM),
    'J': (Ends(4.4, regular=5, black=4.2), CAP_STEM),
    'D': (CAP_STEM, CAP_BEND),
    'B': (CAP_STEM, 6.2),
    'P': (CAP_STEM, 4.6),
    'R': (CAP_STEM, Ends(1.8, regular=2.9, black=1.6)),
    # rounds
    'O': (CAP_BEND, CAP_BEND),
    'Q': (CAP_BEND, 8.6),
    'C': (CAP_BEND, 4.6),
    'G': (CAP_BEND, CAP_STEM),
    'S': (5.8, 5.6),
    # slants
    'A V W X Y': (CAP_SLANT, CAP_SLANT),
    'Z': (4.4, 4.4),
    'K': (CAP_STEM, Ends(1.2, regular=2.3, black=.9)),
}

# ---------- kerning
# Letters that show the same side to a letter before them.
ROUNDS = 'a c d e g o q'
STEMS = 'm n p r u'
CAP_ROUNDS = 'C G O Q'

# Left letters, right letters, value. The first line that names a pair wins, so an exception stands before its rule.
# Kerning with quotes, brackets, dashes and most of the points is in signs.py.
KERN = [
    # T V W Y F P: small letters move in under the arms and slants
    ('T Y', f'{ROUNDS} s', -9.5),
    ('T', f'{STEMS} v w x y z', -7),
    ('Y', STEMS, -6),
    ('Y', 't v w x y z', -3),
    ('V W', f'{ROUNDS} s', -5),
    ('V W', f'{STEMS} y', -2.5),
    ('F', f'{ROUNDS} s', -4),
    ('F', f'{STEMS} y', -2),
    ('P', ROUNDS, -3),
    # the same letters before capitals: A leans the way they do
    ('Y', 'A', -10),
    ('V W P', 'A', -9),
    ('T F', 'A', -8),
    ('T Y', f'{CAP_ROUNDS} S', -3),
    ('V W', CAP_ROUNDS, -2),
    # A and L are open at the top right
    ('A', 'Y', -10),
    ('A', 'V W', -9),
    ('A', 'T', -8),
    ('A', 't v w y', -3),
    ('A', f'{CAP_ROUNDS} U c d e o q', -2),
    ('L', 'T Y', -12),
    ('L', 'V W', -9),
    ('L', 't v w y', -5),
    ('L', CAP_ROUNDS, -2.5),
    ('L', 'A', 1.5),
    # K X R are open at the right, in the middle
    ('K', 'Y', -5),
    ('K', 'V W', -4),
    ('K', 'T', -3),
    ('K X', ROUNDS, -3.5),
    ('K X', 's t u v w y', -2),
    ('K X R', CAP_ROUNDS, -3),
    ('R', 'T V W Y', -2),
    ('R', ROUNDS, -1),
    # round capitals; the tail of Q needs room
    ('Q', 'j', Ends(8, regular=8, black=14.5)),
    ('Q', '. ,', 4.5),
    ('Q', 'A X', 2),
    ('O D Q', 'T X Y', -3.5),
    ('O D Q', 'A V W', -2.5),
    ('B', 'T V W Y', -1.5),

    # r f t l: arms and feet
    ('r', ROUNDS, -2),
    ('r', 'v w y', .5),
    ('r', 'f t', 2.5),
    ('f', f'{ROUNDS} s', -1.5),
    ('t', 'a c d e o q', -1),
    ('l', 'v w y t', -1.5),
    ('l', 's x z', 1.3),
    # k v w x: slants
    ('k', ROUNDS, -4),
    ('k', 'f s t u v w y', -2),
    ('k', 'b h i k l m n p r', -1),
    ('v w', f'{ROUNDS} s', -2),
    ('x', ROUNDS, -2),
    ('c v w', 'f t', 1.2),
    # bowls and rounds
    ('b e o p', 'v w x', -1.5),
    ('a', 'v w', -.8),
    ('c', 'a c d e o q', -1),
    # below the line: two tails must not touch, a point can move in a little over the tail of y
    ('q', 'j', Ends(6, regular=6, black=8.8)),  # q goes straight down into the tail
    ('g j y', 'j', Ends(6, regular=6, black=6.8)),
    ('y', '. ,', -1.5),
]
