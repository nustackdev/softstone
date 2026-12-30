# @softstone/ui

The React components of the [softstone](../README.md) design system. They are made for tools: dashboards, editors, control panels, data viewers. Dense and keyboard first on a desktop, and the same components work on a phone.

![buttons and fields, light and dark](../docs/images/components.png)

## Start

You need React 19 and a bundler that imports css from packages, as Vite, Next.js and webpack do. These steps start from a new Vite app. In an app you have, skip the first two lines.

```sh
npm create vite@latest my-app -- --template react-ts
cd my-app
npm install @softstone/ui
```

Then the styles. Take one of the two ways.

### Without Tailwind

```css src/index.css
@import "@softstone/ui/reset.css";
@import "@softstone/ui/styles.css";

body {
	background: var(--bg-canvas);
	color: var(--text-primary);
	font-family: var(--font-display);
}
```

### With Tailwind 4

```sh
npm install tailwindcss @tailwindcss/vite
```

```ts vite.config.ts
import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

export default defineConfig({ plugins: [react(), tailwindcss()] });
```

```css src/index.css
@import "@softstone/ui/styles.css";
@import "@softstone/ui/theme.css";
@import "tailwindcss";

@layer base {
	body {
		@apply bg-bg-canvas font-display text-text-primary;
	}
}
```

Keep this order: `styles.css` comes first, so your class wins over one of a component. `theme.css` teaches Tailwind our names, for your own classes: `bg-bg-surface`, `text-text-muted`, `shadow-raised`, `dark:`. Tailwind brings the reset itself, so `reset.css` stays out.

### The first component

```tsx src/App.tsx
import {
	Badge,
	Button,
	Card,
	CardAction,
	CardContent,
	CardFooter,
	CardHeader,
	CardTitle,
	Field,
	Input,
} from "@softstone/ui";
import { useState } from "react";

export default function App() {
	const [name, setName] = useState("");
	return (
		<Card style={{ maxWidth: 360, margin: "64px auto" }}>
			<CardHeader>
				<CardTitle>New project</CardTitle>
				<CardAction>
					<Badge>{name || "untitled"}</Badge>
				</CardAction>
			</CardHeader>
			<CardContent>
				<Field label="Name" help="You can change it later">
					<Input value={name} onChange={(event) => setName(event.target.value)} />
				</Field>
			</CardContent>
			<CardFooter>
				<Button disabled={!name}>Create</Button>
			</CardFooter>
		</Card>
	);
}
```

`npm run dev` shows it. Inter and JetBrains Mono are there too: `styles.css` takes them from [`@softstone/fonts`](../fonts/README.md), which comes along with this package.

## Light and dark

Light is the default. The class `dark` on `<html>` makes the page dark, on any other element only the part under it. More in [theming](../docs/theming.md).

## What to import

| Import | Holds |
| --- | --- |
| `@softstone/ui` | every component that works on both desktop and phone, with its hooks |
| `@softstone/ui/touch` | parts for a phone: BottomSheet, Screen, Pager, AppFrame, AppBar, BottomBar |
| `@softstone/ui/chart` | Chart. Brings ECharts |
| `@softstone/ui/code` | Code. Brings CodeMirror |
| `@softstone/ui/markdown` | Markdown. Brings ProseMirror |
| `@softstone/ui/styles.css` | the fonts, the tokens and every class the components use |
| `@softstone/ui/reset.css` | the reset the components count on, for an app without Tailwind |
| `@softstone/ui/theme.css` | the tokens as a Tailwind theme |

The heavy parts have entries of their own, so an app without a chart never loads ECharts.

## Find a component

Storybook has every component with its variants, and pages on type, space, motion, overlays and [how the components work with your router](src/stories/navigation.mdx). It is not online yet. To run it, clone the repo:

```sh
npm install
npm run storybook
```

## Where it stands

The components are older than the rest of softstone. They already take their fonts from `@softstone/fonts`, but they still have colors and sizes of their own and draw [lucide](https://lucide.dev) icons. A restyle will move them to [`@softstone/tokens`](../tokens/README.md) and [`@softstone/icons`](../icons/README.md). Until then, do not load `tokens.css` on a page with these components: [why](../docs/packages.md#ui-and-tokens-on-one-page).

## Work on it

[Add a component](../docs/add-a-component.md) shows how one is made. Run these in the root of the repo:

```sh
npm run storybook          # on port 6006
npm test -w ui             # logic in jsdom, layout in a real Firefox: npx playwright install firefox
npm run build -w ui        # writes dist/
```

| Folder | Holds |
| --- | --- |
| `src/components/` | the components in families, each with its stories and tests next to it |
| `src/lib/` | what several components share |
| `src/stories/` | the pages of Storybook that are about more than one component |
| `src/index.css`, `src/theme.css` | the values, and their names in Tailwind |

## License

[Apache License 2.0](LICENSE.md). The first components were made from those of [shadcn/ui](https://ui.shadcn.com), see [NOTICE](NOTICE).
