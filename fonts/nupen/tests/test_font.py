"""The font as a product: nothing approved has moved, and the three files say the same to every program."""
import json

import pytest
import uharfbuzz as hb

from lock import FILE, kerning, state
from nupen import VERSION, build

LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
SIGNS = '''.,:;!?'"()[]{}/\\|-_+=<>^~`&@#$%*‘’“”‚„‹›«»–—…•·¡¿§¶†‡′″©®™°ªº№''' \
    '''−±×÷≠≈≤≥∞√∑πµμ¬‰£¥¢€₹₿¹²³½¼¾←↑→↓↔↗↘↙↖↵✓✕●○■□▲▼▶◀★⌘⌥⇧'''


def test_nothing_locked_moves(fresh):
    want, have = json.loads(FILE.read_text()), state(fresh['otf'])
    assert [c for c, glyph in want['glyphs'].items() if have['glyphs'].get(c) != glyph] == []
    pairs = want['kerning'].keys() | have['kerning'].keys()
    moved = {p: (want['kerning'].get(p, 0), have['kerning'].get(p, 0)) for p in pairs}
    assert {p: both for p, both in moved.items() if both[0] != both[1]} == {}


def test_the_files_are_current(fresh):
    old = [kind for kind, file in fresh.items()
           if (build.OUT / kind / file.name).read_bytes() != file.read_bytes()]
    assert old == [], 'run python -m nupen.build'


def test_every_character_is_there(fonts):
    for kind, font in fonts.items():
        assert {chr(u) for u in font.getBestCmap()} == set(LETTERS + SIGNS + ' \u00a0'), kind


def test_the_formats_are_equal(fonts):
    """The curves are compared in test_outlines."""
    otf, ttf, woff2 = fonts['otf'], fonts['ttf'], fonts['woff2']
    assert otf.getGlyphOrder() == ttf.getGlyphOrder()
    assert otf.getBestCmap() == ttf.getBestCmap()
    assert kerning(otf) == kerning(ttf)
    for name in otf.getGlyphOrder():
        assert otf['hmtx'][name][0] == ttf['hmtx'][name][0], name
        assert ttf['glyf'][name] == woff2['glyf'][name], name
    for table in ('name', 'cmap', 'hmtx', 'hhea', 'OS/2', 'post', 'GPOS', 'gasp', 'prep', 'meta'):
        assert ttf[table].compile(ttf) == woff2[table].compile(woff2), table


@pytest.mark.parametrize('kind', ['otf', 'ttf', 'woff2'])
def test_metrics(fonts, kind):
    font = fonts[kind]
    head, hhea, os2, post = font['head'], font['hhea'], font['OS/2'], font['post']
    assert (hhea.ascent, hhea.descent, hhea.lineGap) == (930, -250, 0)  # approved: another line moves every text
    assert (hhea.ascent, hhea.descent, hhea.lineGap) == (os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap)
    assert (os2.usWinAscent, -os2.usWinDescent) == (hhea.ascent, hhea.descent)
    assert head.yMax <= os2.usWinAscent and -head.yMin <= os2.usWinDescent  # else windows cuts it off
    assert post.underlineThickness == os2.yStrikeoutSize
    assert post.underlinePosition - post.underlineThickness > os2.sTypoDescender


def test_the_line_under_a_text_has_the_place_of_the_underscore(fonts):
    glyph, post = fonts['ttf']['glyf']['underscore'], fonts['ttf']['post']
    assert (glyph.yMax, glyph.yMax - glyph.yMin) == (post.underlinePosition, post.underlineThickness)


def test_glyphs_state_their_real_left_side(fonts):
    """Freetype moves a glyph by the difference, on linux and android."""
    ttf = fonts['ttf']
    assert [n for n in ttf.getGlyphOrder() if ttf['hmtx'][n][1] != getattr(ttf['glyf'][n], 'xMin', 0)] == []


def test_names(fonts):
    for font in fonts.values():
        names = {record.nameID: str(record) for record in font['name'].names}
        assert (names[1], names[2], names[4], names[6]) == ('nupen', 'Bold', 'nupen Bold', 'nupen-Bold')
        assert names[0] == build.COPYRIGHT and names[13] == build.LICENSE
        assert names[5] == f'Version {VERSION}' and round(font['head'].fontRevision, 3) == float(VERSION)
        assert font['OS/2'].usWeightClass == 700
        assert font['OS/2'].fsSelection == 1 << 5 | 1 << 7 and font['head'].macStyle == 1


def shaped(file, text, script):
    """the advances as harfbuzz sets the text, the shaper in browsers, android and linux"""
    buffer = hb.Buffer()
    buffer.add_str(text)
    buffer.direction, buffer.script, buffer.language = 'ltr', script, 'en'
    hb.shape(hb.Font(hb.Face(hb.Blob.from_file_path(str(file)))), buffer)
    assert all(info.codepoint for info in buffer.glyph_infos), f'{text} has a glyph that is missing'
    return [position.x_advance for position in buffer.glyph_positions]


@pytest.mark.parametrize('kind', ['otf', 'ttf'])
@pytest.mark.parametrize('script', ['Latn', 'Zyyy'])  # words, and signs that stand alone
@pytest.mark.parametrize('text, kern', [('Yo', -68), ('AV', -65), ('To', -68), ('->', -18), ('nn', 0), ('n ', 0)])
def test_shaping(fresh, kind, script, text, kern):
    alone = [shaped(fresh[kind], c, script)[0] for c in text]
    assert shaped(fresh[kind], text, script) == [alone[0] + kern, alone[1]]
