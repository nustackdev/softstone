import type { Meta, StoryObj } from "@storybook/react-vite";
import { ErrorBoundary } from "./error-boundary";

function Broken(): never {
	throw new Error("the data has no rows");
}

/** The part that throws is replaced by its error, the rest stays. */
export const Default: StoryObj = {
	render: () => (
		<div className="flex max-w-md flex-col gap-4 p-8 text-base text-text-primary">
			<p>This part is fine.</p>
			<ErrorBoundary label="Revenue chart">
				<Broken />
			</ErrorBoundary>
			<p>So is this one.</p>
		</div>
	),
};

const meta: Meta = {
	title: "Status/ErrorBoundary",
};

export default meta;
