import { useTranslation } from 'react-i18next';
import GenericDashboard from './GenericDashboard';

import BarPlot from '../components/dashboard/BarPlot';
import PopulationPyramid from '../components/dashboard/PopulationPyramid';
import MapLocations from '../components/dashboard/MapLocations';

export default function DemographicDashboard() {
  const { t } = useTranslation();

  const plots = {
    'map-locations': {
      plotType: 'map_locations',
      render: (title:string, data: any) => (
        <MapLocations 
          title={t(`demographic.${title}`)} 
          data={data} 
        />
      )
    },
    'population-pyramid': {
      plotType: 'population_pyramid',
      render: (title:string, data: any) => (
        <PopulationPyramid 
          title={t(`demographic.${title}`)} 
          data={data} 
        />
      )
    },
    'bar-plot': {
      plotType: 'variable_counts',
      initialVariable: 'socioeconomic_status',
      render: (title:string, data: any) => (
        <BarPlot
          title={t(title)}
          orientation='v'
          data={data}
        />
      )
    }
  };

  return (
    <GenericDashboard
      title={t('demographic.title')}
      plots={plots}
    />
  );
}
