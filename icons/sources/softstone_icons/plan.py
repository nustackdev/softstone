"""What is drawn, what is approved and what is open.

    uv run python -m softstone_icons.plan        every category and every batch, in numbers
    uv run python -m softstone_icons.plan 1      the icons of a batch and where each of them stands"""
import re
import sys

from softstone_icons.library import CATEGORIES, ROOT, listed, load, names


def batches():
    """{number: (title, names)} from docs/batches.md"""
    out, number = {}, None
    for row in (ROOT / 'docs/batches.md').read_text().splitlines():
        head = re.match(r'## (\d+)\. (.+)', row)
        if head:
            number = int(head[1])
            out[number] = head[2], []
        elif number and row.startswith('- `'):
            out[number][1].extend(name.strip() for name in row.split(':', 1)[1].split(','))
    return out


def stands(name):
    return load(name).status if name in names() else 'open'


def count(some):
    have = [stands(name) for name in some]
    return f'{have.count("approved"):4} approved {have.count("draft"):4} draft {have.count("open"):4} open'


def main(arguments):
    if arguments:
        title, some = batches()[int(arguments[0])]
        print(f'{title}: {count(some)}')
        for name in some:
            print(f'{stands(name):9} {name}')
        return
    for key, title in CATEGORIES.items():
        print(f'{title:32}{count([name for name, category in listed().items() if category == key])}')
    print(f'{"together":32}{count(listed())}\n')
    for number, (title, some) in batches().items():
        print(f'{f"{number}. {title}":32}{count(some)}')


if __name__ == '__main__':
    main(sys.argv[1:])
