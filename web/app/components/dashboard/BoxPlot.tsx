import Plot from 'react-plotly.js';
import { convertLabel, convertVariable } from '../../lib/utils.js';

export interface BoxPlotProps {
  readonly xAxis: string;
  readonly yAxis: string;
  readonly traces: Array<{
    readonly label: string;
    readonly observations: number[];
  }>;
}

export default function BoxPlot({ title, data }: { title: string, data: BoxPlotProps }) {
  const colors = ['#10b981', '#14b8a6', '#06b6d4', '#0ea5e9', '#3b82f6', '#6366f1'];
  const boxColors = data.traces.map((_, index) => colors[index % colors.length]);
  return (
    <Plot
      data={data.traces.map((trace, index) => ({
        type: 'box',
        name: convertLabel(trace.label),
        y: trace.observations,
        marker: { color: boxColors[index] },
      }))}
      layout={{
        autosize: true,
        title: { text: title },
        xaxis: {
          title: {
            text: convertVariable(data.xAxis)
          }
        },
        yaxis: {
          title: {
            text: convertVariable(data.yAxis)
          }
        }
      }}
      useResizeHandler={true}
      style={{ 
        minHeight: "500px",
      }}
      config={{
        responsive: true,
        displaylogo: false
      }}
    />
  );
}