"""Copies the lucide icons of docs/list.md out of the installed package lucide-react:

    uv run python reference/update.py path/to/node_modules/lucide-react

They stand next to ours in every sheet. reference/LICENSE is their license and is copied with them."""
import html
import json
import re
import sys
from pathlib import Path

from softstone_icons.library import listed

HERE = Path(__file__).resolve().parent


def inner(file):
    """what stands inside the svg of an icon"""
    text = file.read_text()
    alias = re.search(r"export \{ default \} from '\./([\w-]+)\.js'", text)
    if alias:
        return inner(file.with_name(f'{alias[1]}.js'))
    shapes = re.findall(r'\[\s*"(\w+)",\s*\{(.*?)\}\s*\]', text, re.S)
    out = ''
    for tag, attributes in shapes:
        pairs = [(k, v) for k, v in re.findall(r'"?([\w-]+)"?: "([^"]*)"', attributes) if k != 'key']
        out += f'<{tag} ' + ' '.join(f'{k}="{html.escape(v)}"' for k, v in pairs) + '/>'
    return out


def main(package):
    package = Path(package)
    icons = {name: inner(package / 'dist/esm/icons' / f'{name}.js') for name in listed()}
    version = json.loads((package / 'package.json').read_text())['version']
    (HERE / 'lucide.json').write_text(json.dumps({'version': version, 'icons': icons}, indent=0) + '\n')
    (HERE / 'LICENSE').write_text((package / 'LICENSE').read_text())
    print(f'{len(icons)} icons of lucide {version}')


if __name__ == '__main__':
    main(sys.argv[1])
