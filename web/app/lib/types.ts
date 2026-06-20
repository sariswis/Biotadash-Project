export type JsonData = {
    [key: string]: string | number | boolean | Date | JsonData | JsonData[];
};
  
export type AvailableVariables = string[] | string[][];

export type LoadAvailableVarsResponse = {
    number_of_inputs: number;
    available_variables: AvailableVariables;
    input_labels: string[];
    split: boolean;
    title?: string;
};