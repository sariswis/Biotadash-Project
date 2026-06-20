import { api } from './axios.config';
import { keysToCamelCase } from './utils';
import type { JsonData, AvailableVariables, LoadAvailableVarsResponse } from './types';

const baseURL = 'plots';

export const fetchAvailableVariables = async (
  plotType: string,
  t: (key: string) => string,
  initialVariable?: string
): Promise<{
  numberOfInputs: number;
  availableVariables: AvailableVariables;
  inputLabels: string[];
  splitVariables: boolean;
  selectedVariables: string[];
  title: string | null;
  usingSentTitle: boolean;
}> => {
  const url = `${baseURL}/${plotType}/available_info`;
  
  try {
    const res = await api.get<LoadAvailableVarsResponse>(url);
    const numberOfInputs = res.data.number_of_inputs;
    const vars = res.data.available_variables;
    const inputLabels = res.data.input_labels;
    const split = res.data.split !== false;
    const title = res.data.title;

    const isMultiSelect = (v: AvailableVariables): v is string[][] => Array.isArray(v[0]);

    let selectedVariables: string[] = [];
    
    if (numberOfInputs === 0) {
      selectedVariables = ['__NO_VAR__'];
    } else if (numberOfInputs < 0) {
      // For multiple inputs
      const defaultVars = Array.isArray(vars[0]) ? vars[0] : vars as string[];
      selectedVariables = defaultVars.slice(0, 4); // Default to first 4 variables
    } else {
      if (isMultiSelect(vars)) {
        // If initial variables are provided, try to use them
        if (initialVariable) {
          const initialVars = initialVariable.split(',');
          
          // Make sure we have enough variables for each input slot
          if (initialVars.length >= numberOfInputs) {
            selectedVariables = [];
            
            // For each group of variables, find the matching variable or use default
            for (let i = 0; i < numberOfInputs; i++) {
              const currentVar = initialVars[i];
              const currentGroup = vars[i] || [];
              
              // Check if the variable exists in the current group
              if (currentGroup.includes(currentVar)) {
                selectedVariables.push(currentVar);
              } else {
                // Use the first variable from the group as fallback
                selectedVariables.push(currentGroup[0] || '');
              }
            }
          } else {
            // Not enough initial variables, use defaults from each group
            selectedVariables = vars.slice(0, numberOfInputs).map(group => group[0] || '');
          }
        } else {
          // No initial variables, use the first variable from each group
          selectedVariables = vars.slice(0, numberOfInputs).map(group => group[0] || '');
        }
      } else {
        // Handle the case for a single group
        if (initialVariable) {
          const initialVars = initialVariable.split(',');
          // Filter to ensure all initial variables exist in available vars
          const validInitialVars = initialVars.filter(v => (vars as string[]).includes(v));
          selectedVariables = validInitialVars.length > 0 ? validInitialVars : [(vars as string[])[0]];
        } else {
          selectedVariables = [(vars as string[])[0]];
        }
      }
    }

    return {
      numberOfInputs,
      availableVariables: vars,
      inputLabels,
      splitVariables: split,
      selectedVariables,
      title: title ? t(title) : null,
      usingSentTitle: Boolean(title),
    };
  } catch (error: any) {
    throw new Error('error.fetch_error_message');
  }
};

export const fetchPlotData = async (
  plotType: string,
  selectedVariables: string[],
  numberOfInputs: number
): Promise<JsonData> => {
  var plotDataBaseURL = `${baseURL}/${plotType}`;

  try {
    if (selectedVariables.length === 0 || selectedVariables.includes(null as any)) {
      throw new Error("Invalid variable selection");
    }

    const needsVariable = numberOfInputs !== 0;

    if (!needsVariable) {
      // Simple case: no variables needed
      const res = await api.get(plotDataBaseURL);
      return keysToCamelCase(res.data);
    }

    // Complex case: variables needed
    const queryParam = encodeURIComponent(selectedVariables.join(','));

    const res = await api.get(`${plotDataBaseURL}?variable=${queryParam}`);
    return keysToCamelCase(res.data);
  } catch (error: any) {
    if (error.message === "Invalid variable selection") {
      throw new Error('error.invalid_variable_selection');
    }
    throw new Error('error.fetch_error_message');
  }
};