import { type JSX } from 'react';
import Card from '../components/dashboard/Card';

interface DashboardProps {
  readonly title: string;
  readonly plots: Record<string, {
    readonly plotType: string;
    readonly initialVariable?: string;
    readonly hasCardTitle?: boolean;
    readonly hasTitleParam?: boolean; 
    readonly render: ((title: string, data: any) => JSX.Element) | ((data: any) => JSX.Element);
  }>;
}

export default function GenericDashboard({ title, plots }: DashboardProps) {
  return (
    <div className="container mx-auto p-6">
      <h1 className="text-2xl font-bold mb-4">{title}</h1>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {Object.entries(plots).map(([plot, { plotType, initialVariable, hasCardTitle, hasTitleParam, render }]) => (
          <Card
            key={plot}
            plotType={plotType}
            initialVariable={initialVariable}
            hasCardTitle={hasCardTitle}
            hasTitleParam={hasTitleParam}
            render={render}
          />
        ))}
      </div>
    </div>
  );
}
