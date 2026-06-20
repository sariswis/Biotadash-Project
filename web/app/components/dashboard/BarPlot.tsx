import Plot from 'react-plotly.js';
import { useTranslation } from 'react-i18next';
import { convertLabel, convertVariable } from '../../lib/utils.js';

interface BarPlotProps {
  readonly variable: string;
  readonly labels: string[];
  readonly counts: number[];
}

export default function BarPlot({ title, orientation, data }: { title?: string, orientation: "v" | "h" | undefined, data: BarPlotProps }) {
  const { t } = useTranslation();

  const labels = data.labels.map((label) => convertLabel(label));

  const colors = ['#f97316', '#eab308', '#84cc16', '#06b6d4', '#9333ea'];
  const barColors = data.labels.map((_, index) => colors[index % colors.length]);
  
  // For horizontal orientation, reverse arrays to maintain visual order
  const displayLabels = orientation === 'v' ? labels : [...labels].reverse();
  const displayValues = orientation === 'v' ? data.counts : [...data.counts].reverse();
  const isDecimal = data.counts.some((value) => value % 1 !== 0);
  const numericLabel = isDecimal ? t('labels.percentage') : t('labels.frequency');

  return (
    <Plot
      data={[
        {
          type: 'bar',
          orientation: orientation,
          x: orientation === 'v' ? displayLabels : displayValues,
          y: orientation === 'v' ? displayValues : displayLabels,
          marker: { color: barColors },
        },
      ]}
      layout={{
        autosize: true,
        title: { text: title },
        xaxis: {
          automargin: true,
          title: {
            text: orientation === 'v' ? convertVariable(data.variable) : numericLabel
          },
        },
        yaxis: {
          automargin: true,
          title: {
            text: orientation === 'v' ? numericLabel : convertVariable(data.variable),
            standoff: orientation === 'v' ? 20 : 30
          },
          ticksuffix: orientation === 'v' ? '' : '  ',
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