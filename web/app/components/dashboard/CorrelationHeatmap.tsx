import Plot from 'react-plotly.js';
import type { Annotations } from 'plotly.js';
import { useTranslation } from 'react-i18next';

interface CorrelationHeatmapProps {
  readonly labels: string[];
  readonly z: number[][];
}

export default function CorrelationHeatmap({ title, data }: { title: string, data: CorrelationHeatmapProps }) {
  const { t } = useTranslation();
  const labels = data.labels.map((label) => t(`short_variables.${label}`, { defaultValue : t(`variables.${label}`)}));
  
  const annotations = [];
  for (let i = 0; i < data.z.length; i++) {
    for (let j = 0; j < data.z[i].length; j++) {
      annotations.push({
        xref: 'x',
        yref: 'y',
        x: labels[j],
        y: labels[i],
        text: data.z[i][j].toFixed(2), // Format to 2 decimal places
        font: {
          color: Math.abs(data.z[i][j]) > 0.5 ? 'white' : 'black' // Adjust text color based on cell value
        },
        showarrow: false
      });
    }
  }

  return (
    <Plot
      data={[
        {
          type: 'heatmap',
          name: title,
          x: labels,
          y: [...labels].reverse(),
          z: [...data.z].reverse(),
          zmin: -1,
          zmax: 1,
        },
      ]}
      layout={{
        autosize: true,
        title: { text: title },
        annotations: annotations as Partial<Annotations>[],
        xaxis: {
          tickangle: 45,
          automargin: true
        },
        yaxis: {
          automargin: true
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