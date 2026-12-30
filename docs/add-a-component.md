# Add a component

## Before you start

- **Is it one?** A component belongs here when any app could use it. What knows your data belongs in your app
- **Is it there?** Look in Storybook. A new variant is often better than a new component
- **Is it a part?** What only one component needs stays inside its file

## The files

A component lives in its family, under `ui/src/components/<family>/`:

```
status/
  badge.tsx              the component
  badge.stories.tsx      what Storybook shows
  badge.test.tsx         logic, in jsdom. Only if there is logic
  badge.browser.test.tsx what needs a real layout: focus, wrapping, scrolling. Only if it matters
```

[`status-dot.tsx`](../ui/src/components/status/status-dot.tsx) is a small one to read first, [`button.tsx`](../ui/src/components/actions/button.tsx) the next.

## Write it

```tsx
import { cva, type VariantProps } from "class-variance-authority";
import type * as React from "react";
import { cn } from "../../lib/utils";

const tagVariants = cva("inline-flex items-center rounded-sm px-1.5 text-xs font-medium", {
	variants: {
		tone: {
			neutral: "bg-bg-hover text-text-secondary",
			danger: "bg-status-danger-wash text-status-danger",
		},
	},
	defaultVariants: { tone: "neutral" },
});

export interface TagProps extends React.ComponentProps<"span">, VariantProps<typeof tagVariants> {}

export function Tag({ className, tone, ...props }: TagProps) {
	return <span data-slot="tag" className={cn(tagVariants({ tone }), className)} {...props} />;
}

export { tagVariants };
```

- **Props in, callbacks out.** A component loads nothing and stores nothing outside the page
- **It is the element it draws.** Take the props of that element and pass them on, `ref` and `className` included. The class of the app comes last, so it wins
- **Roles, never colors.** `text-status-danger`, not `text-red-600` and not a hex. See [theming](theming.md)
- **Whole class names.** Tailwind reads the source as text, so a name put together at run time (`bg-${tone}`) never gets its css
- **Shared looks come from `lib/recipes.ts`:** heights, focus ring, hover, rows of a menu
- **Built on Radix** when there is a primitive for it. It brings the keyboard and the roles for screen readers
- **`data-slot`** names each part, for tests and for styles from outside
- **On a phone**, `useTouch()` says whether a finger is used. Width is another question: ask the container (`@container`), not the window
- **The comment on top** says why it is as it is. The code already says what it does

## Show it

1. Export the component, its props and its variants from [`ui/src/index.ts`](../ui/src/index.ts). What only makes sense on a phone goes to `touch.ts`. What brings a heavy library gets an entry of its own, like `chart.ts`
2. Write the stories: `Default`, and `Matrix` with every variant and size. The title is `Family/Name`
3. Add it to the fitting page in `ui/src/stories/kitchen-sink/`. That page shows it next to its neighbors, light and dark

## Check it

- With the keyboard alone: reach it, use it, leave it, and see where you are
- Light and dark, with the switch in the toolbar of Storybook
- With Touch on, and in the narrow frame, in the same toolbar
- The Accessibility tab of Storybook is clean
- With reduced motion it still makes sense

Then run the checks, as [Contributing](../CONTRIBUTING.md#check) says, and add a line to the [changelog](../CHANGELOG.md).
