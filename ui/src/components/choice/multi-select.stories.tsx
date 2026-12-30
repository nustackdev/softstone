import type { Meta, StoryObj } from "@storybook/react-vite";
import { useState } from "react";
import { MultiSelect } from "./multi-select";

const SIZES = ["sm", "md", "lg"] as const;
const PACKAGES = ["react", "radix", "tailwind", "vite", "storybook", "vitest", "biome"].map(
	(value) => ({ value, label: value }),
);

function Sample({ seed = ["react", "radix"] }: { seed?: string[] }) {
	const [value, setValue] = useState(seed);
	return (
		<MultiSelect
			aria-label="Packages"
			className="w-64"
			options={PACKAGES}
			value={value}
			onValueChange={setValue}
			placeholder="Pick packages"
		/>
	);
}

const Label = ({ children }: { children: string }) => (
	<div className="mb-3 font-mono text-xs uppercase tracking-widest text-text-muted">{children}</div>
);

const noop = () => {};

export const Default: StoryObj = {
	render: () => (
		<div className="p-8">
			<Sample />
		</div>
	),
};

export const Matrix: StoryObj = {
	render: () => (
		<div className="p-8 space-y-6 max-w-sm">
			<div>
				<Label>sizes</Label>
				<div className="space-y-3">
					{SIZES.map((s) => (
						<MultiSelect
							key={s}
							aria-label={s}
							size={s}
							options={PACKAGES}
							value={["react"]}
							onValueChange={noop}
						/>
					))}
				</div>
			</div>
			<div>
				<Label>states</Label>
				<div className="space-y-3">
					<Sample seed={[]} />
					<Sample seed={["react", "radix", "tailwind", "vite"]} />
					<MultiSelect
						aria-label="disabled"
						disabled
						options={PACKAGES}
						value={["react"]}
						onValueChange={noop}
					/>
					<MultiSelect
						aria-label="invalid"
						invalid
						options={PACKAGES}
						value={[]}
						placeholder="Pick at least one"
						onValueChange={noop}
					/>
				</div>
			</div>
		</div>
	),
};

// Opened at load: in touch mode a bottom sheet with the search on top, the
// options as rows and Done under them; on desktop the anchored list.
export const Open: StoryObj = {
	render: () => (
		<div className="p-8">
			<Sample />
		</div>
	),
	play: async ({ canvasElement }) => {
		canvasElement.querySelector<HTMLElement>('[data-slot="multi-select-trigger"]')?.click();
	},
};

const meta: Meta = {
	title: "Choice/MultiSelect",
};

export default meta;
