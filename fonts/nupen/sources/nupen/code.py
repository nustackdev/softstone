"""Signs for code and text. Everything comes from pieces that are already there: bars and quotes, the bend, the ends of
v and x. In Bold, lines of code are 15.4 thick, signs next to brackets 16.2 to 16.8, the small raised ones 11 to 14."""
from .capitals import N
from .measures import ASCENDER, CAP_HEIGHT, OVERSHOOT, X_HEIGHT, Ends
from .pen import Outline, flipped, glyph, mirrored
from .pieces import arm_end, bowl, box, open_round, ring, stroke
from .signs import (
    BRACKET_BOTTOM,
    BRACKET_TOP,
    MATHS_MIDDLE,
    QUOTE,
    by_small_bar,
    by_small_stem,
    comma_shape,
    crossings,
    edges,
    exclam,
    glyph_pair,
    level_bar,
    placed,
    question,
    quote_step,
    quote_width,
    slash,
)

RAISED_TOP = CAP_HEIGHT + OVERSHOOT  # where the raised signs end


# ---------- open angles
def angle(width, height, thickness, corner):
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


def small_angle(w):
    """one half of a guillemet, in the middle of the small letters"""
    return angle(w.by_width(32), 51, w.by_bar(14.4), w.by_bar(5.8)).shift(0, X_HEIGHT / 2)


@glyph_pair('<', '>')
def less(w):
    width = w.by_width(55)
    return angle(width, 62, w.by_bar(15.4), w.by_bar(6.2)).shift(0, MATHS_MIDDLE), width


@glyph_pair('‹', '›')
def guilsinglleft(w):
    return small_angle(w), w.by_width(32)


@glyph_pair('«', '»')
def guillemotleft(w):
    step = w.at(30.5, regular=26.5, black=35)
    return small_angle(w).add(small_angle(w).shift(step)), step + w.by_width(32)


@glyph('^')
def asciicircum(w):
    """v turned, small, up where the capitals end: level feet, blunt top"""
    width, foot, end = w.at(56, regular=52, black=65), w.at(18, regular=12.4, black=22.6), w.by_stem(6.4)
    half = [(foot, 56, end), (0, 56, end), (width / 2 - end, RAISED_TOP, w.by_stem(6))]
    inner = RAISED_TOP - w.at(16.5, regular=11.5, black=20.5)
    return Outline([*half, *mirrored(half, width), (width / 2, inner, w.by_inner_corner(3.2))]), width


# ---------- lines
@glyph('\\')
def backslash(w):
    outline, width = slash(w)
    return outline.mirror(width), width


@glyph('|')
def bar(w):
    stem = w.by_stem(16.2)
    return Outline(box(0, BRACKET_BOTTOM, stem, BRACKET_TOP, w.by_stem(7))), stem


@glyph('~')
def asciitilde(w):
    """One bend up, and the same bend turned. It stays wide, then turns; the arms lean outward, their ends are flat and
    square to the stroke."""
    width, end = w.by_width(69), w.by_bar(5.6)
    foot, top = w.at(12.4, regular=12, black=14.6), w.at(6.6, regular=6.6, black=7.6)
    half = [(0, -foot, 0), (w.by_width(9), top, (13, 13)), (w.by_width(25), top, (8, 16))]
    other_half = [(width - x, -y, flipped(corner)) for x, y, corner in half[::-1]]
    thickness = w.at(15.2, regular=10.8, black=18)
    outline = Outline(stroke(half + other_half, [thickness] * 5, (end, end), (end, end)))
    return placed(outline, MATHS_MIDDLE)


@glyph('`')
def grave(w):
    lean, end = 17.8, w.by_stem(5.8)
    width = lean + w.by_stem(14.2)
    return Outline([(0, ASCENDER, w.by_stem(7)), (w.at(19.5, regular=13.2, black=25), ASCENDER, w.by_stem(7.2)),
                    (width, 77, end), (lean, 77, end)]), width


# ---------- primes: the wedge of the straight quote, leaning
def prime_width(w):
    return 9.2 + w.by_stem(16.2)


def prime(w, x=0):
    foot, top = w.by_stem(5.2), w.by_stem(6.6)
    return [(x, 70, foot), (x + 9.2, ASCENDER, top), (x + prime_width(w), ASCENDER, top),
            (x + w.by_stem(11.6), 70, foot)]


@glyph('′')
def minute(w):
    return Outline(prime(w)), prime_width(w)


@glyph('″')
def second(w):
    step = w.at(25.5, regular=20.5, black=31.5)
    return Outline(prime(w), prime(w, step)), step + prime_width(w)


# ---------- quotes on the line, turned ! and ?
@glyph('‚')
def quotesinglbase(w):
    return Outline(comma_shape(w, 0, 0, QUOTE)), quote_width(w)


@glyph('„')
def quotedblbase(w):
    return Outline(comma_shape(w, 0, 0, QUOTE), comma_shape(w, quote_step(w), 0, QUOTE)), quote_step(w) + quote_width(w)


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
    width, stem, bar = w.by_width(58), by_small_stem(w, 16.6), w.at(13.6, regular=10, black=15.2)
    top, bottom = CAP_HEIGHT + 2 - bar / 2, -21 + bar / 2
    middle, sixth = (top + bottom) / 2, (top - bottom) / 6
    left, right = 2.4 + stem / 2, width - stem / 2
    lean = 2.6  # how far a spine lies over its middle on the left, and under it on the right

    def upper_spine(x):
        return middle + sixth + lean - 2 * lean * (x - left) / (right - left)

    def lower_spine(x):
        return 2 * middle - upper_spine(width - x)

    def half():
        across = w.at(20, regular=23, black=20)  # so two bends share one edge of the counter without a step
        into, out = (across, 16.5), (16.5, across)
        end = .4 * width  # inside the other half
        line = [(width - 5, top, 0), (left, top, into),
                (left, upper_spine(left), out), (right, upper_spine(right), into),
                (right, lower_spine(right), out), (end, lower_spine(end), 0)]
        outer, inner = arm_end(bar)
        return Outline(stroke(line, [bar, stem, bar, stem, bar], (inner, outer), (12, 0)))

    outline = half().add(half().turn(width, 2 * middle))
    return outline.weld(w.by_inner_corner(3), (4, middle + sixth + 6), (width - 4, middle - sixth - 6)), width


@glyph('¶')
def paragraph(w):
    """the bowl of q, open like all the others, and two stems"""
    width, stem, bar = w.at(79, regular=71, black=90), w.by_stem(15.4), w.by_bar(14)
    end = w.by_stem(6.6)
    bottom, bowl_bottom = -18, 40
    first, second = width - 2 * stem - 15.6, width - stem  # the left sides of the two stems
    outline = bowl(0, bowl_bottom, first + stem, CAP_HEIGHT, stem, bar, w.by_inner_corner(4.4), 'left', 0)
    outline.add(box(first, bottom, first + stem, CAP_HEIGHT, [0, 0, end, end]),
                box(second, bottom, width, CAP_HEIGHT, [0, w.by_stem(6.8), end, end]),
                box(first + stem - 8, CAP_HEIGHT - bar, width - 8, CAP_HEIGHT, 0))
    roof = CAP_HEIGHT - bar
    return outline.weld(w.by_inner_corner(2.6), (first, bowl_bottom), (first + stem, roof), (second, roof)), width


def dagger_with(w, *levels):
    """a stem with a bar at each of these heights"""
    width, stem, bar = w.by_width(50), w.by_stem(16.8), w.by_bar(14.6)
    left, right = edges(width / 2, stem)
    outline = Outline(box(left, -18, right, CAP_HEIGHT, w.by_stem(7.2)), *(level_bar(width, y, bar) for y in levels))
    for y in levels:
        outline.weld(w.by_inner_corner(2.4), *crossings((left, right), edges(y, bar)))
    return outline, width


@glyph('†')
def dagger(w):
    return dagger_with(w, 66)


@glyph('‡')
def daggerdbl(w):
    return dagger_with(w, 66, 13)


# ---------- small and raised: drawn again for their size
@glyph('°')
def degree(w):
    size = w.at(40, regular=38, black=43)
    return ring(0, RAISED_TOP - size, size, RAISED_TOP, by_small_stem(w, 11.2), by_small_bar(w, 10.4)), size


# The raised o and a stand on the same bar in º ª №, so none of them is taken for a degree.
RAISED_BOTTOM = RAISED_TOP - 54


def raised_width(w):
    return w.by_width(46)


def raised_bar(w, left):
    top = RAISED_BOTTOM - 15.3
    return box(left + 1.5, top - by_small_bar(w, 12.8), left + raised_width(w) - 1.5, top, by_small_bar(w, 5.6))


def raised_o(w, left=0):
    outline = ring(left, RAISED_BOTTOM, left + raised_width(w), RAISED_TOP, by_small_stem(w, 14), by_small_bar(w, 12.4))
    return outline.add(raised_bar(w, left))


@glyph('º')
def ordmasculine(w):
    return raised_o(w), raised_width(w)


@glyph('ª')
def ordfeminine(w):
    raised_a = bowl(0, RAISED_BOTTOM, raised_width(w), RAISED_TOP - 1, by_small_stem(w, 14), by_small_bar(w, 12.4),
                    w.by_inner_corner(3.4), 'left', by_small_stem(w, 6))
    return raised_a.add(raised_bar(w, 0)), raised_width(w)


@glyph('№')
def numero(w):
    outline, width = N(w)
    left = width + 11
    return outline.add(raised_o(w, left)), left + raised_width(w)


@glyph('™')
def trademark(w):
    stem, bar, corner = by_small_stem(w, 12), by_small_bar(w, 11), by_small_stem(w, 4.8)
    bottom, top = CAP_HEIGHT - 47, CAP_HEIGHT
    t_width, m_width = w.at(38, regular=36, black=41), w.at(57, regular=53, black=64)
    m_left = t_width + 6.5
    left, right = edges(t_width / 2, stem)
    inner = w.by_inner_corner(2.6)
    small_t = [(0, top, corner), (t_width, top, corner), (t_width, top - bar, corner), (right, top - bar, inner),
               (right, bottom, corner), (left, bottom, corner), (left, top - bar, inner), (0, top - bar, corner)]
    middle = m_left + m_width / 2
    outside = [(m_left + stem, bottom, corner), (m_left, bottom, corner), (m_left, top, corner),
               (m_left + by_small_stem(w, 7.4), top, 4.4),
               (middle - .7, top - 23, 2.2)]  # the left leg, then down into the middle
    inside = [(m_left + m_width - stem, top - w.at(20, regular=17.5, black=22), 1.4),
              # up the right leg
              (middle + w.at(4.6, regular=3.8, black=5.2), bottom + w.at(13, regular=15.5, black=11), 3.8)]  # and down
    small_m = [*outside, *mirrored(outside, 2 * middle), *inside, *mirrored(inside, 2 * middle)]
    return Outline(small_t, small_m), m_left + m_width


# ---------- signs in a ring
def circled(w, outline, width, height):
    """an even ring, a little taller than wide, with a small capital in the middle"""
    ring_width, ring_height = w.at(111, regular=109, black=115), w.at(113, regular=111, black=117)
    bottom = (CAP_HEIGHT - ring_height) / 2
    outline.shift((ring_width - width) / 2 + .8, (CAP_HEIGHT - height) / 2)
    return ring(0, bottom, ring_width, bottom + ring_height, by_small_stem(w, 12.6),
                by_small_bar(w, 12.2)).add(outline), ring_width


@glyph('©')
def copyright_sign(w):
    width, height = w.at(50, regular=48, black=52), 58
    outline = Outline(open_round(width, 0, height, by_small_stem(w, 14.4), by_small_bar(w, 13)))
    return circled(w, outline, width, height)


@glyph('®')
def registered(w):
    """a small R: stem, bowl, leg"""
    width, bowl_width = w.at(50.5, regular=47.5, black=55), w.at(46, regular=44, black=50)
    height, stem, bar = 58.5, by_small_stem(w, 14), by_small_bar(w, 11.6)
    bowl_bottom = w.at(19.5, regular=21, black=18.5)
    small_r = Outline(box(0, 0, stem, height, by_small_stem(w, 5)))
    small_r.add(bowl(0, bowl_bottom, bowl_width, height, stem, bar, 3, 'right'))
    leg_top, flat, end = w.at(38, regular=35.5, black=40), by_small_stem(w, 15), by_small_stem(w, 5.4)
    small_r.add([(leg_top - flat + .5, bowl_bottom + 6, 0), (leg_top, bowl_bottom + 6, 0), (width, 0, end),
                 (width - flat - .5, 0, end)])
    small_r.weld(w.by_inner_corner(2), (stem, bowl_bottom), (leg_top - flat + 3, bowl_bottom),
                 (leg_top + .7, bowl_bottom + 2.6))
    return circled(w, small_r, width - .5, height)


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
    ('\\', 'j', Ends(3, regular=3, black=6)),
    ('\\', 'g y', 3),
    ('§ ¶', 'j', Ends(0, regular=0, black=4)),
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
    ('¿', 'j', Ends(7, regular=7, black=10.5)),
    ('¡', 'j', 7),
    ('Q', '¿', Ends(0, regular=0, black=4)),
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
