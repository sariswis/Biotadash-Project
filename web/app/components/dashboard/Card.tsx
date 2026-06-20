import { useEffect, useState, type JSX } from 'react';
import { useTranslation } from 'react-i18next';
import { SkeletonPlot } from './SkeletonPlot';
import VariableSelect from './VariableSelect';
import { VariableMultiSelect } from './VariableMultiSelect';
import type { JsonData, AvailableVariables } from '../../lib/types';
import {
  fetchAvailableVariables,
  fetchPlotData,
} from '../../lib/plot.service';
import { getDefaultTitle, getErrorKey } from '../../lib/utils';

interface CardProps {
  readonly plotType: string;
  readonly initialVariable?: string;
  readonly hasCardTitle?: boolean;
  readonly hasTitleParam?: boolean;
  readonly render: ((title: string, data: JsonData) => JSX.Element) | ((data: JsonData) => JSX.Element);
}

export default function Card({
  plotType,
  initialVariable,
  hasCardTitle,
  hasTitleParam = true,
  render,
}: CardProps) {
  const { t } = useTranslation();
  const [data, setData] = useState<JsonData | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const [title, setTitle] = useState<string | null>(null);
  const [usingSentTitle, setUsingSentTitle] = useState<boolean>(false);
  const [selectedVariables, setSelectedVariables] = useState<string[]>([]);
  const [numberOfInputs, setNumberOfInputs] = useState<number>(0);
  const [availableVariables, setAvailableVariables] = useState<AvailableVariables>([]);
  const [inputLabels, setInputLabels] = useState<string[]>([]);
  const [splitVariables, setSplitVariables] = useState<boolean>(true);

  const isMultiSelect = (vars: AvailableVariables): vars is string[][] =>
    Array.isArray(vars) && Array.isArray(vars[0]);

  // 1. Load metadata and initial variable selection
  useEffect(() => {
    let isMounted = true;
    setLoading(true);
    
    fetchAvailableVariables(plotType, t, initialVariable)
      .then((res) => {
        if (!isMounted) return;
        
        setNumberOfInputs(res.numberOfInputs);
        setAvailableVariables(res.availableVariables);
        setInputLabels(res.inputLabels);
        setSplitVariables(res.splitVariables);
        setSelectedVariables(res.selectedVariables);
        
        if (res.title) {
          setTitle(res.title);
          setUsingSentTitle(res.usingSentTitle);
        }
      })
      .catch((err) => {
        if (isMounted) {
          setError(getErrorKey(err as Error));
          setLoading(false);
        }
      })
      
    return () => { isMounted = false; };
  }, [plotType, initialVariable, t]);

  // 2. Fetch plot data when variables change
  useEffect(() => {
    if (selectedVariables.length === 0 || selectedVariables.includes(null as any)) return;
    
    let isMounted = true;
    setLoading(true);
    setError(null);

    fetchPlotData(plotType, selectedVariables, numberOfInputs)
      .then((result) => {
        if (isMounted) setData(result);
      })
      .catch((err) => {
        if (isMounted) setError(getErrorKey(err as Error));
      })
      .finally(() => {
        if (isMounted) setLoading(false);
      });
      
    return () => { isMounted = false; };
  }, [selectedVariables, plotType, numberOfInputs]);

  // 3. Set default title if not sent from backend
  useEffect(() => {
    if (!selectedVariables.length) return;
    
    const defaultTitle = getDefaultTitle(selectedVariables, usingSentTitle, t);
    if (defaultTitle) setTitle(defaultTitle);
  }, [selectedVariables, usingSentTitle, t]);

  const handleVariableChange = (index: number, value: string) => {
    setSelectedVariables((prev) => {
      const newVars = [...prev];
      newVars[index] = value;
      return newVars;
    });
  };

  const renderContent = () => {
    if (loading) return <SkeletonPlot />;
    if (error) return <p className="mt-3 mb-2 text-red-600">{t(error)}</p>;
    if (data)
      return (
        <div className="w-full h-full">
          {hasTitleParam
            ? (render as (title: string, data: JsonData) => JSX.Element)(title || '', data)
            : (render as (data: JsonData) => JSX.Element)(data)}
        </div>
      );
    return <></>;
  }

  return (
    <div className="bg-white shadow-md rounded-lg p-3 flex flex-col h-full">
      {title && hasCardTitle && <h2 className="text-xl font-semibold mb-3">{title}</h2>}

      <div className="flex flex-wrap items-center justify-start gap-2 mb-4">
        {numberOfInputs !== 0 && (
          numberOfInputs < 0 ? (
            // MultiSelect for unlimited variables case
            <div className="w-full">
              <VariableMultiSelect
                defaultOptions={(availableVariables as string[]).map((v) => ({
                  label: t(`variables.${v}`),
                  value: v,
                }))}
                selected={selectedVariables}
                onChange={setSelectedVariables}
                emptyIndicator={<p className="text-center text-gray-500">{t('labels.no_options')}</p>}
                className="w-full"
                maxSelected={15}
              />
            </div>
            // SingleSelect for fixed number of inputs
          ) : isMultiSelect(availableVariables) ? (
            availableVariables.map((group, index) => (
              <VariableSelect
                key={index}
                selectedVariable={selectedVariables[index]}
                setSelectedVariable={(value) => handleVariableChange(index, value)}
                availableVariables={group}
                inputLabel={inputLabels[index]}
              />
            ))
            // SingleSelect for single variable case
          ) : (
            <VariableSelect
              selectedVariable={selectedVariables[0]}
              setSelectedVariable={(value) => handleVariableChange(0, value)}
              availableVariables={availableVariables as string[]}
              inputLabel={inputLabels[0]}
            />
          )
        )}
      </div>

      <div className="flex-grow overflow-hidden relative">
        {renderContent()}
      </div>
    </div>
  );
}