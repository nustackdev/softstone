// @softstone/ui/chart: charts, drawn from an ECharts option.
//
// An entry of its own because it brings ECharts, which loads the first time a
// chart mounts. `chartTheme` and `readChartTokens` are for an ECharts instance
// of your own that should look the same.

export {
	Chart,
	type ChartClick,
	type ChartHandle,
	type ChartOption,
	type ChartProps,
} from "./components/data/chart";
export { registerChartMap } from "./lib/chart/load";
export { mergeOption } from "./lib/chart/option";
export { type ChartFit, type ChartTokens, chartTheme, readChartTokens } from "./lib/chart/theme";
