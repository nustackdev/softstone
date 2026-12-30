// One ECharts option per kind of chart, for the stories that show them all.

import type { ChartOption } from "../lib/chart/option";
import samples from "./chart-samples.json";

export type SampleName = keyof typeof samples;

type Sample = { option: ChartOption; height: number };

export const SAMPLES = samples as Record<SampleName, Sample>;
