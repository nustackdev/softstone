import type { Meta, StoryObj } from "@storybook/react-vite";
import { CopyButton } from "./copy-button";

const COMMAND = "npm install @softstone/ui";

/** It stands in the top corner of the nearest positioned box. */
export const Default: StoryObj = {
	render: () => (
		<div className="p-8">
			<div className="relative max-w-md rounded-md border border-border-subtle bg-bg-sunken p-3 font-mono text-sm text-text-primary">
				{COMMAND}
				<CopyButton text={COMMAND} label="Copy the command" />
			</div>
		</div>
	),
};

const meta: Meta = {
	title: "Actions/CopyButton",
};

export default meta;
