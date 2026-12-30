import type { Meta, StoryObj } from "@storybook/react-vite";
import { FileText } from "lucide-react";
import { PageLink } from "./page-link";

const PAGES = [
	{
		title: "Weekly review",
		icon: "lucide:calendar-check",
		description: "What moved, what is stuck",
	},
	{ title: "Reading list", icon: "emoji:📚", description: "Papers and long posts, newest first" },
	{ title: "Ideas", icon: "gricon:ideas", description: "Not decided, not forgotten" },
];

/** A row in a list of pages. */
export const Default: StoryObj = {
	render: () => (
		<div className="flex max-w-md flex-col p-8">
			{PAGES.map((p) => (
				<PageLink key={p.title} href="#" {...p} meta="2d" />
			))}
			<PageLink href="#" title="A page with no icon and a letter for a mark" mark="A" />
		</div>
	),
};

/** A tile in a grid of pages. */
export const Tile: StoryObj = {
	render: () => (
		<div className="grid max-w-3xl grid-cols-3 gap-4 p-8">
			{PAGES.map((p) => (
				<PageLink key={p.title} variant="tile" href="#" {...p} meta="Edited 2 days ago" />
			))}
		</div>
	),
};

/** A mention in the run of a text. */
export const Inline: StoryObj = {
	render: () => (
		<p className="max-w-md p-8 text-base leading-6 text-text-primary">
			The notes are in <PageLink variant="inline" href="#" icon={FileText} title="Weekly review" />{" "}
			and the rest is in <PageLink variant="inline" href="#" icon="emoji:📚" title="Reading list" />
			.
		</p>
	),
};

const meta: Meta = {
	title: "Nav/PageLink",
};

export default meta;
