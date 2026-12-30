# softstone

softstone is a warm and reliable design system.

![the word softstone in five weights of its typeface](fonts/softstone-display/docs/family.svg)

It has a typeface of its own, 1500 icons, the values for color, type, space and motion, and React components for tools and dashboards.

| Folder | Package | Holds |
| --- | --- | --- |
| [`ui/`](ui/README.md) | `@softstone/ui` | React components for desktop and phone |
| [`icons/`](icons/README.md) | `@softstone/icons` | 1500 icons, outlined and filled, as React components and svg files |
| [`fonts/`](fonts/README.md) | `@softstone/fonts` | the typeface softstone display, with Inter and JetBrains Mono |
| [`tokens/`](tokens/README.md) | `@softstone/tokens` | color, type, space, shape, elevation and motion, for css, Tailwind, TypeScript and design tools |

![a few of the icons, each outlined and filled](icons/proofs/icons.png)

## Start

> The packages are not on npm yet. They come out as 0.1.0.

```sh
npm install @softstone/ui @softstone/icons
```

```css
@import "@softstone/ui/reset.css";
@import "@softstone/ui/styles.css";
```

```tsx
import { Trash2 } from "@softstone/icons";
import { Button } from "@softstone/ui";

export function Remove() {
	return (
		<Button variant="destructive">
			<Trash2 /> Remove
		</Button>
	);
}
```

The [README of ui](ui/README.md#start) goes through it step by step, with Tailwind and without.

![buttons, light and dark](docs/images/components.png)

## See it here

```sh
npm install
npm run storybook
```

You need Node 22.18 or newer. Storybook opens on port 6006 and shows every component.

For the icons and the typeface, open [icons/specimen/index.html](icons/specimen/index.html) and [fonts/softstone-display/specimen/index.html](fonts/softstone-display/specimen/index.html) in a browser. Each is one file and works offline.

## Read on

- [The docs](docs/index.md): the principles, how the packages fit together, theming
- [Contributing](CONTRIBUTING.md): set up the repo, change something, check it
- [Changelog](CHANGELOG.md)

## License

softstone is open source. The code, the tokens and the icons are under the [Apache License 2.0](LICENSE.md), softstone display is under the [SIL Open Font License 1.1](fonts/softstone-display/OFL.txt).

Inter, JetBrains Mono and the lucide icons kept for reference are the work of others and carry their own licenses next to the files.
