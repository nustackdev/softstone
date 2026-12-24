"""Signs for code and text. Everything comes from pieces that are already there: bars and quotes, the bend, the ends of
v and x. Lines of code are 15.4 thick, signs next to brackets 16.2 to 16.8, the small raised ones 11 to 14."""
from .capitals import N
from .measures import ASCENDER, CAP_HEIGHT, OVERSHOOT, X_HEIGHT
from .pen import Outline, flipped, glyph, mirrored
from .pieces import arm_end, bowl, box, open_round, ring, stroke
from .signs import (
    BRACKET_BOTTOM,
    BRACKET_TOP,
    MATHS_MIDDLE,
    QUOTE,
    QUOTE_STEP,
    QUOTE_WIDTH,
    comma_shape,
    crossings,
    edges,
    exclam,
    glyph_pair,
    level_bar,
    placed,
    question,
    slash,
)

RAISED_TOP = CAP_HEIGHT + OVERSHOOT  # where the raised signs end


# ---------- open angles
def angle(width, height, thickness, corner=6.2):
    """An open angle with its point on the left, its middle at y = 0. The ends are cut square, like those of the arrow.

    The blunt point and the square ends change the size, so the line is corrected until the angle fits."""
    line_width, line_height = width, height
    for _ in range(8):
        line = [(line_width, line_height / 2, 0), (0, 0, -2.5), (line_width, -line_height / 2, 0)]
        outline = Outline(stroke(line, [thickness, thickness], (corner, corner), (corner, corner)))
        left, bottom, right, top = outline.bounds
        line_width += width - (right - left)
        line_height += height - (top - bottom)
    return outline.shift(-left)


def small_angle():
    """one half of a guillemet, in the middle of the small letters"""
    return angle(32, 51, 14.4, 5.8).shift(0, X_HEIGHT / 2)


@glyph_pair('<', '>')
def less(w):
    return angle(55, 62, 15.4).shift(0, MATHS_MIDDLE), 55


@glyph_pair('‹', '›')
def guilsinglleft(w):
    return small_angle(), 32


@glyph_pair('«', '»')
def guillemotleft(w):
    step = 30.5
    return small_angle().add(small_angle().shift(step)), step + 32


@glyph('^')
def asciicircum(w):
    """v turned, small, up where the capitals end: level feet, blunt top"""
    width, foot = 56, 18
    half = [(foot, 56, 6.4), (0, 56, 6.4), (width / 2 - 6.4, RAISED_TOP, 6)]
    return Outline([*half, *mirrored(half, width), (width / 2, RAISED_TOP - 16.5, 3.2)]), width


# ---------- lines
@glyph('\\')
def backslash(w):
    outline, width = slash(w)
    return outline.mirror(width), width


@glyph('|')
def bar(w):
    return Outline(box(0, BRACKET_BOTTOM, 16.2, BRACKET_TOP, 7)), 16.2


@glyph('~')
def asciitilde(w):
    """One bend up, and the same bend turned. It stays wide, then turns; the arms lean outward, their ends are flat and
    square to the stroke."""
    width = 69
    half = [(0, -12.4, 0), (9, 6.6, (13, 13)), (25, 6.6, (8, 16))]
    other_half = [(width - x, -y, flipped(corner)) for x, y, corner in half[::-1]]
    return placed(Outline(stroke(half + other_half, [15.2] * 5, (5.6, 5.6), (5.6, 5.6))), MATHS_MIDDLE)


@glyph('`')
def grave(w):
    return Outline([(0, ASCENDER, 7), (19.5, ASCENDER, 7.2), (32, 77, 5.8), (17.8, 77, 5.8)]), 32


# ---------- primes: the wedge of the straight quote, leaning
PRIME_WIDTH = 25.4


def prime(x):
    return [(x, 70, 5.2), (x + 9.2, ASCENDER, 6.6), (x + PRIME_WIDTH, ASCENDER, 6.6), (x + 11.6, 70, 5.2)]


@glyph('′')
def minute(w):
    return Outline(prime(0)), PRIME_WIDTH


@glyph('″')
def second(w):
    step = 25.5
    return Outline(prime(0), prime(step)), step + PRIME_WIDTH


# ---------- quotes on the line, turned ! and ?
@glyph('‚')
def quotesinglbase(w):
    return Outline(comma_shape(0, 0, QUOTE)), QUOTE_WIDTH


@glyph('„')
def quotedblbase(w):
    return Outline(comma_shape(0, 0, QUOTE), comma_shape(QUOTE_STEP, 0, QUOTE)), QUOTE_STEP + QUOTE_WIDTH


@glyph('¡')
def exclamdown(w):
    """turned within the small letters: its dot ends at the x-height"""
    outline, width = exclam(w)
    return outline.turn(width, X_HEIGHT), width


@glyph('¿')
def questiondown(w):
    outline, width = question(w)
    return outline.turn(width, X_HEIGHT), width


# ---------- text signs
@glyph('§')
def section(w):
    """Two s, one in the other: the spine of each closes the round of the other. The lower half is the upper one,
    turned."""
    width, stem, bar = 58, 16.6, 13.6
    top, bottom = CAP_HEIGHT + 2 - bar / 2, -21 + bar / 2
    middle, sixth = (top + bottom) / 2, (top - bottom) / 6
    left, right = 2.4 + stem / 2, width - stem / 2
    lean = 2.6  # how far a spine lies over its middle on the left, and under it on the right

    def upper_spine(x):
        return middle + sixth + lean - 2 * lean * (x - left) / (right - left)

    def lower_spine(x):
        return 2 * middle - upper_spine(width - x)

    def half():
        into, out = (20, 16.5), (16.5, 20)
        end = .4 * width  # inside the other half
        line = [(width - 5, top, 0), (left, top, into),
                (left, upper_spine(left), out), (right, upper_spine(right), into),
                (right, lower_spine(right), out), (end, lower_spine(end), 0)]
        outer, inner = arm_end(bar)
        return Outline(stroke(line, [bar, stem, bar, stem, bar], (inner, outer), (12, 0)))

    outline = half().add(half().turn(width, 2 * middle))
    return outline.weld(3, (4, middle + sixth + 6), (width - 4, middle - sixth - 6)), width


@glyph('¶')
def paragraph(w):
    """the bowl of q, open like all the others, and two stems"""
    width, stem, bar = 79, 15.4, 14
    bottom, bowl_bottom = -18, 40
    first, second = width - 2 * stem - 15.6, width - stem  # the left sides of the two stems
    outline = bowl(0, bowl_bottom, first + stem, CAP_HEIGHT, stem, bar, 4.4, 'left', 0)
    outline.add(box(first, bottom, first + stem, CAP_HEIGHT, [0, 0, 6.6, 6.6]),
                box(second, bottom, width, CAP_HEIGHT, [0, 6.8, 6.6, 6.6]),
                box(first + stem - 8, CAP_HEIGHT - bar, width - 8, CAP_HEIGHT, 0))
    return outline.weld(2.6, (first, bowl_bottom), (first + stem, CAP_HEIGHT - bar), (second, CAP_HEIGHT - bar)), width


def dagger_with(*levels):
    """a stem with a bar at each of these heights"""
    width, stem, bar = 50, 16.8, 14.6
    left, right = edges(width / 2, stem)
    outline = Outline(box(left, -18, right, CAP_HEIGHT, 7.2), *(level_bar(width, y, bar) for y in levels))
    for y in levels:
        outline.weld(2.4, *crossings((left, right), edges(y, bar)))
    return outline, width


@glyph('†')
def dagger(w):
    return dagger_with(66)


@glyph('‡')
def daggerdbl(w):
    return dagger_with(66, 13)


# ---------- small and raised: drawn again for their size
@glyph('°')
def degree(w):
    return ring(0, RAISED_TOP - 40, 40, RAISED_TOP, 11.2, 10.4), 40


# The raised o and a stand on the same bar in º ª №, so none of them is taken for a degree.
RAISED_WIDTH = 46
RAISED_BOTTOM = RAISED_TOP - 54


def raised_bar(left):
    return box(left + 1.5, RAISED_BOTTOM - 28.1, left + RAISED_WIDTH - 1.5, RAISED_BOTTOM - 15.3, 5.6)


def raised_o(left):
    return ring(left, RAISED_BOTTOM, left + RAISED_WIDTH, RAISED_TOP, 14, 12.4).add(raised_bar(left))


@glyph('º')
def ordmasculine(w):
    return raised_o(0), RAISED_WIDTH


@glyph('ª')
def ordfeminine(w):
    raised_a = bowl(0, RAISED_BOTTOM, RAISED_WIDTH, RAISED_TOP - 1, 14, 12.4, 3.4, 'left', 6)
    return raised_a.add(raised_bar(0)), RAISED_WIDTH


@glyph('№')
def numero(w):
    outline, width = N(w)
    left = width + 11
    return outline.add(raised_o(left)), left + RAISED_WIDTH


@glyph('™')
def trademark(w):
    stem, bar, corner = 12, 11, 4.8
    bottom, top = CAP_HEIGHT - 47, CAP_HEIGHT
    t_width, m_width, m_left = 38, 57, 38 + 6.5
    left, right = edges(t_width / 2, stem)
    small_t = [(0, top, corner), (t_width, top, corner), (t_width, top - bar, corner), (right, top - bar, 2.6),
               (right, bottom, corner), (left, bottom, corner), (left, top - bar, 2.6), (0, top - bar, corner)]
    middle = m_left + m_width / 2
    outside = [(m_left + stem, bottom, corner), (m_left, bottom, corner), (m_left, top, corner),
               (m_left + 7.4, top, 4.4), (middle - .7, top - 23, 2.2)]  # the left leg, then down into the middle
    inside = [(m_left + m_width - stem, top - 20, 1.4), (middle + 4.6, bottom + 13, 3.8)]  # up the right leg and down
    small_m = [*outside, *mirrored(outside, 2 * middle), *inside, *mirrored(inside, 2 * middle)]
    return Outline(small_t, small_m), m_left + m_width


# ---------- signs in a ring
def circled(outline, width, height):
    """an even ring, a little taller than wide, with a small capital in the middle"""
    ring_width, ring_height = 111, 113
    bottom = (CAP_HEIGHT - ring_height) / 2
    outline.shift((ring_width - width) / 2 + .8, (CAP_HEIGHT - height) / 2)
    return ring(0, bottom, ring_width, bottom + ring_height, 12.6, 12.2).add(outline), ring_width


@glyph('©')
def copyright_sign(w):
    width, height = 50, 58
    return circled(Outline(open_round(width, 0, height, 14.4, 13)), width, height)


@glyph('®')
def registered(w):
    """a small R: stem, bowl, leg"""
    height, stem, bar = 58.5, 14, 11.6
    bowl_bottom = 19.5
    small_r = Outline(box(0, 0, stem, height, 5)).add(bowl(0, bowl_bottom, 46, height, stem, bar, 3, 'right'))
    small_r.add([(23.5, bowl_bottom + 6, 0), (38, bowl_bottom + 6, 0), (50.5, 0, 5.4), (35, 0, 5.4)])
    small_r.weld(2, (stem, bowl_bottom), (26, bowl_bottom), (38.7, bowl_bottom + 2.6))
    return circled(small_r, 50, height)


# ---------- spacing
SIDES = {
    '< >': (5, 5),
    '‹ › « »': (5.5, 5.5),
    '^': (4, 4),
    '\\': (1.8, 1.8),
    '|': (10, 10),
    '~': (6, 6),
    '`': (5, 5),
    '′ ″': (4, 4),
    '‚ „': (5.5, 5.5),
    '¡': (7, 8.6),
    '¿': (5, 4),
    '§': (5.5, 5.5),
    '¶': (5.5, 9),
    '† ‡': (5.2, 5.2),
    '° º': (5, 5),
    'ª': (5, 6.5),
    '№': (9.8, 6),
    '™': (3, 7),
    '© ®': (7, 7),
}
KERN = [
    # code
    ('- =', '>', -2.5),
    ('<', '- =', -2.5),
    ('<', '/', -2),
    ('/', '>', -3.5),
    ('/', '\\', 3),
    ('\\', '/', 3),
    ('\\', '\\', -8),
    ('\\', 'T V W Y', -7),
    ('\\', 'j g y', 3),
    ('A', '\\', -7),
    ('T V W Y', '\\', 4),
    ('g y j', '\\', 1),
    ('( [ {', '\\', 3),
    # angles
    ('< ‹ «', 'T V W Y', -4),
    ('T V W Y', '> › »', -4),
    ('T V W Y', '‹ «', -8),
    ('› »', 'T V W Y', -8),
    ('A v w x r k', '‹ «', -2.5),
    ('› »', 'A v w x', -2.5),
    # quotes on the line, turned ! and ?
    ('‚ „', 'T V W Y', -10),
    ('‚ „', 'v w y', -5),
    ('‚ „', 'j', 7),
    ('T V W Y P', '‚ „', -13),
    ('¿', 'T V W Y', -5),
    ('¿ ¡', 'j', 7),
    # raised signs
    ('L', '^ ` ° ™ ′ ″', -12),
    ('A', '^ ` ° ™ ′ ″', -7),
    ('A', 'º ª', -2),
    ('T V W Y', '™ ° º ª ′ ″', 2),
    ('f', '™ ° º ª ` ′ ″', 4),
    ('a e o s n m u r', '` ™', -1.5),
    ('^ ` °', 'A', -9),
    ('º ª', 'A', -2),
    ('` ′ ″', 'a c d e g o q s', -3),
    ('° ™ ′ ″', '. , …', -9),
    ('^', '. ,', -9),
    # text signs
    ('r f t', '† ‡', 3),
    ('k R', '© ®', 3),
]
