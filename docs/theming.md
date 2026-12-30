# Theming

There are two themes, light and dark. Both are complete, and every component works in both.

## Colors have roles

A component never asks for a color. It asks for a role: the ground of a card, text that is less important, the fill of a dangerous button. Each theme says which color that is.

```css
.note {
	background: var(--bg-surface);      /* a role: right in both themes */
	color: #4e5158;                     /* a color: wrong in one of them */
}
```

So use roles in your own code too. Then the dark theme costs you nothing.

## In ui

Light is the default. The class `dark` makes everything under it dark:

```html
<html class="dark">
```

To follow the system, set it before the page draws:

```html
<script>
	const dark = matchMedia("(prefers-color-scheme: dark)").matches;
	document.documentElement.classList.toggle("dark", dark);
</script>
```

The class also works on a part of the page. Menus, dialogs and tooltips open at the end of `<body>`, so they take the theme of the page and not of that part.

The roles you need most:

| Role | In Tailwind | For |
| --- | --- | --- |
| `--bg-canvas` | `bg-bg-canvas` | the page |
| `--bg-surface` | `bg-bg-surface` | cards, panels, inputs |
| `--bg-elevated` | `bg-bg-elevated` | menus, dialogs |
| `--text-primary`, `--text-secondary`, `--text-muted` | `text-text-primary` | text, from the most to the least important |
| `--border-default` | `border-border-default` | lines |
| `--accent`, `--accent-text` | `bg-accent`, `text-accent-text` | the main action, as a fill and as text |
| `--status-ok`, `--status-warn`, `--status-danger`, `--status-info` | `text-status-ok` | states |

The word is there twice in Tailwind (`bg-bg-canvas`) because the first is the property and the second belongs to the name. All roles, with their values in both themes, are in Storybook under Docs, Tokens.

## In tokens

`@softstone/tokens` is newer and does it in its own way. Dark is the default, and an attribute switches:

```html
<html data-mode="light-1">
```

Its roles are finer: 371 of them, named by property, meaning and emphasis, such as `--role-bg-danger-subtle`. The [README of tokens](../tokens/README.md#in-css) shows how to use them. When the components move to the tokens, there will be one way.

## A theme of your own

Not supported yet. You can overwrite a role in your css, and the components will follow, but the names may change with the restyle, and nothing checks the contrast of your colors.
