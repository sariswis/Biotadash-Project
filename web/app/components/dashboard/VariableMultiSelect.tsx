'use client';

import { useTranslation } from 'react-i18next';
import React, { useMemo } from 'react';
import MultipleSelector from '~/components/ui/multiple-selector';

export interface Option {
  readonly label: string;
  readonly value: string;
  readonly [key: string]: string | boolean | undefined;
}

interface VariableMultiSelectProps {
  readonly defaultOptions: Option[];
  readonly selected: string[];
  readonly onChange: (values: string[]) => void;
  readonly emptyIndicator?: React.ReactNode;
  readonly className?: string;
  readonly maxSelected?: number;
}

export const VariableMultiSelect: React.FC<VariableMultiSelectProps> = ({
  defaultOptions,
  selected,
  onChange,
  emptyIndicator,
  className,
  maxSelected,
}) => {
  const { t } = useTranslation();
  // Convert selected string[] to Option[]
  const selectedOptions = useMemo(
    () => defaultOptions.filter((opt) => selected.includes(opt.value)),
    [defaultOptions, selected]
  );

  return (
    <MultipleSelector
      value={selected.map((val) => ({
        label: defaultOptions.find((opt) => opt.value === val)?.label ?? val,
        value: val,
      }))}
      onChange={(options) => onChange(options.map((opt) => opt.value))}
      defaultOptions={defaultOptions}
      placeholder={t('labels.select_variables')}
      emptyIndicator={emptyIndicator}
      className={className}
      maxSelected={maxSelected}
  />
  );
};
