import { useTranslation } from 'react-i18next';
import GenericDashboard from './GenericDashboard';

import BoxPlot from '../components/dashboard/BoxPlot';
import BarPlot from '../components/dashboard/BarPlot';
import ScatterPlot from '../components/dashboard/ScatterPlot';

export default function MicroorganismsDashboard() {
  const { t } = useTranslation();

  const plots = {
    'boxplot-alpha-diversity': {
      plotType: 'alpha_diversity_metrics',
      render: (title: string, data: any) => (
        <BoxPlot
          title={t(`microorganisms.${title}`)}
          data={data} 
        />
      )
    },
    'h-bar-plot-top-of-rank': {
      plotType: 'taxonomic_rank_top_counts',
      initialVariable: 'phylum',
      render: (title: string, data: any) => (
        <BarPlot
          title={t(`microorganisms.${title}`)}
          orientation="h"
          data={data}
        />
      )
    },
    'pcoa-beta-diversity': {
      plotType: 'beta_diversity_metrics',
      render: (title:string, data: any) => (
        <ScatterPlot
          title={t(`microorganisms.${title}`)}
          data={data}
        />
      )
    },
  };

  return (
    <GenericDashboard
      title={t('microorganisms.title')}
      plots={plots}
    />
  );
}
