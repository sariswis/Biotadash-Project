import { useTranslation } from 'react-i18next';
import GenericDashboard from './GenericDashboard';

import PiePlot from '../components/dashboard/PiePlot';
import ScatterPlot from '../components/dashboard/ScatterPlot';
import CorrelationHeatmap from '../components/dashboard/CorrelationHeatmap';

export default function ClinicalDashboard() {
  const { t } = useTranslation();

  const plots = {
    'pie-plot': {
      plotType: 'pie_plot',
      render: (title:string, data: any) => (
        <PiePlot
          title={t(title)}
          data={data}
        />
      )
    },
    'scatter-plot': {
      plotType: 'scatter_plot',
      initialVariable: 'BMI,insulin,sex',
      render: (title:string, data: any) => (
        <ScatterPlot
          title={t(`clinical.${title}`)}
          data={data}
        />
      )
    },
    'correlation-heatmap': {
      plotType: 'correlation_heatmap',
      render: (title:string, data: any) => (
        <CorrelationHeatmap
          title={t(`clinical.${title}`)}
          data={data}
        />
      )
    }
  };

  return (
    <GenericDashboard
      title={t('clinical.title')}
      plots={plots}
    />
  );
}

