import Plot from 'react-plotly.js';
import { useTranslation } from 'react-i18next';

interface PopulationPyramidProps {
  readonly womenBins: number[];
  readonly menBins: number[];
  readonly y: number[];
}

export default function PopulationPyramid({ title, data }: { title: string, data: PopulationPyramidProps }) {
  const { t } = useTranslation();
  return (
    <Plot
      data={[
        {
          type: 'bar',
          orientation: 'h',
          name: t('labels.men'),
          x: data.menBins,
          y: data.y,
          marker: { color: '#0e7490' },
        },
        {
          type: 'bar',
          name: t('labels.women'),
          orientation: 'h',
          x: data.womenBins,
          y: data.y,
          marker: { color: '#be185d' },
        },
      ]}
      layout={{
        autosize: true,
        title: { text: title },
        barmode: 'overlay',
        xaxis: {
          title: {
            text: t('labels.frequency')
          }
        },
        yaxis: {
          automargin: true,
          title: {
            text: t('variables.age'),
            standoff: 15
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