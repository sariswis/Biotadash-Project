import Plot from 'react-plotly.js';
import { convertLabel, convertVariable } from '../../lib/utils.js';

interface ScatterPlotProps {
  readonly xAxis: string;
  readonly yAxis: string;
  readonly traces: Array<{
    readonly label: string;
    readonly x: string[];
    readonly y: number[];
  }>;
}

export default function ScatterPlot({ title, data }: { title: string, data: ScatterPlotProps }) {
  const colors = ['#2563eb', '#eab308', '#dc2626',  '#22c55e', '#c026d3', '#06b6d4', '#020617', '#64748b'];
  return (
    <Plot
      data={data.traces.map((trace, i) => ({
        type: 'scatter',
        mode: 'markers',
        name: convertLabel(trace.label),
        x: trace.x,
        y: trace.y,
        marker: { color: colors[i] },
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
        minHeight: "500px"
      }}
      config={{
        responsive: true,
        displaylogo: false
      }}
    />
  );
}