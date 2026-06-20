import Plot from 'react-plotly.js';
import { convertLabel } from '../../lib/utils.js';

interface PiePlotProps {
  readonly labels: string[];
  readonly counts: number[];
}

export default function PiePlot({ title, data }: { title: string, data: PiePlotProps }) {
  const labels = data.labels.map((label) => convertLabel(label));
  
  const colors = ['#f97316', '#f59e0b', '#84cc16', '#06b6d4', '#9333ea'];
  return (
    <Plot
      data={[
        {
          type: 'pie',
          name: title,
          labels: labels,
          values: data.counts,
          marker: { color: colors },
        },
      ]}
      layout={{
        autosize: true,
        title: { text: title }
      }}
      style={{ 
        minHeight: "500px"
      }}
      useResizeHandler={true}
      config={{
        responsive: true,
        displaylogo: false
      }}
    />
  );
}