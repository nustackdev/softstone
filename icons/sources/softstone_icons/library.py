"""Finds the icons. An icon is one file in icons/, or a variation in variants/, and says everything about itself."""
import importlib.util
import re
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

from softstone_icons.icon import Icon

ROOT = Path(__file__).resolve().parents[2]
ICONS = Path(__file__).with_name('icons')
VARIANTS = ROOT / 'variants'
STATES = 'outlined', 'filled'
STATUS = 'draft', 'approved'
CATEGORIES = {
    'arrows': 'Arrows and motion',
    'signs': 'Chevrons, signs, menus, lists',
    'status': 'Circles, squares, status',
    'files': 'Files, folders, documents',
    'writing': 'Writing, books, text',
    'people': 'People, talk, mail, time',
    'layout': 'Layout, tables, view, tools',
    'code': 'Code, data, systems',
    'media': 'Media, devices, charts',
    'things': 'Things, places, nature, ideas',
    'life': 'Work, money, life',
}


@dataclass
class Entry:
    """an icon and what its file says about it"""
    name: str
    icon: Icon
    lucide: str = ''    # the lucide icon it stands for
    category: str = ''  # a key of CATEGORIES
    tags: list = field(default_factory=list)  # words people search with
    status: str = ''    # draft until it went through the whole loop
    allowed: dict = field(default_factory=dict)  # {rule of the check: why this icon may break it}
    curve: str = ''     # why it has a natural curve, if it has one


def names(status=None):
    every = sorted(file.stem for file in ICONS.glob('*.py'))
    return [n for n in every if load(n).status == status] if status else every


def variants(name='*'):
    """variations that wait for a choice: variants/key-1, variants/key-2"""
    return sorted(f'variants/{file.stem}' for file in VARIANTS.glob(f'{name}-[0-9].py'))


def listed():
    """{name: category} of every icon in docs/list.md, in its order"""
    out, category = {}, None
    for row in (ROOT / 'docs/list.md').read_text().splitlines():
        if row.startswith('Category `'):
            category = row.split('`')[1]
        elif row.startswith('#'):
            category = None
        elif category and row:
            out |= {name.strip('* '): category for name in row.split(',')}
    return out


@cache
def load(name):
    """an icon by its name, or a variation by variants/name-1"""
    file = ROOT / f'{name}.py' if name.startswith('variants/') else ICONS / f'{name}.py'
    if not file.exists():
        raise FileNotFoundError(f'there is no icon {name}: {file} is missing')
    spec = importlib.util.spec_from_file_location('icon_' + re.sub(r'\W', '_', name), file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    tags = [t.strip() for t in getattr(module, 'TAGS', '').split(',') if t.strip()]
    return Entry(name, module.draw(), getattr(module, 'LUCIDE', ''), getattr(module, 'CATEGORY', ''), tags,
                 getattr(module, 'STATUS', ''), getattr(module, 'ALLOWED', {}),
                 getattr(module, 'CURVE', ''))
