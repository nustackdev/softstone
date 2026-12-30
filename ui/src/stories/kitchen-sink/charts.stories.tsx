// Kitchen sink: every kind of chart, drawn by the one Chart component from an
// ECharts option, light and dark side by side. Gauge, which is plain svg and
// not an ECharts chart, closes the page.

import type { Meta, StoryObj } from "@storybook/react-vite";
import { Chart } from "../../components/data/chart";
import { Gauge } from "../../components/status/gauge";
import { SAMPLES, type SampleName } from "../chart-samples";
import { Block, Row, SinkPage, sinkParameters, ThemePair } from "./frame";

const GAUGE_TONES = ["accent", "accent2", "info", "ok", "warn", "danger"] as const;

// Row label to samples.
const ROWS: [string, SampleName[]][] = [
	["Line", ["line", "line-time"]],
	["Area, stacked", ["area-stacked"]],
	["Bar", ["bar", "bar-stacked"]],
	["Bar, horizontal", ["bar-horizontal"]],
	["Scatter", ["scatter"]],
	["Histogram", ["histogram"]],
	["Boxplot", ["boxplot"]],
	["Candlestick", ["candlestick"]],
	["Heatmap", ["heatmap"]],
	["Pie", ["pie", "donut"]],
	["Funnel", ["funnel"]],
	["Radar", ["radar"]],
	["Treemap", ["treemap"]],
	["Sunburst", ["sunburst"]],
	["Sankey", ["sankey"]],
	["Gauge", ["gauge"]],
];

function Charts() {
	return (
		<Block title="Charts">
			{ROWS.map(([label, names]) => (
				<Row key={label} label={label} className="grid grid-cols-1 gap-4 xl:grid-cols-2">
					{names.map((name) => (
						<Chart key={name} {...SAMPLES[name]} />
					))}
				</Row>
			))}
			<Row label="Sparkline">
				{[0, 1, 2, 3].map((i) => (
					<div key={i} className="w-28">
						<Chart
							option={{ ...SAMPLES.sparkline.option, color: [`var(--chart-${i + 1})`] }}
							height={28}
						/>
					</div>
				))}
			</Row>
			<Row label="Gauge">
				{GAUGE_TONES.map((tone, i) => (
					<Gauge key={tone} size="sm" tone={tone} value={30 + i * 12} label={tone} />
				))}
				<Gauge size="md" value={72} label="CPU" />
				<Gauge size="lg" value={41} label="Memory" />
			</Row>
		</Block>
	);
}

export const Default: StoryObj = {
	name: "Charts",
	render: () => (
		<SinkPage
			title="Charts"
			description="Every kind of chart: one component, the ECharts option says which."
		>
			<ThemePair>
				<Charts />
			</ThemePair>
		</SinkPage>
	),
};

const meta: Meta = {
	title: "Kitchen Sink/Charts",
	parameters: sinkParameters,
};

export default meta;
