import { clsx, type ClassValue } from "clsx"
import { twMerge } from "tailwind-merge"
import { useTranslation } from 'react-i18next';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

// Utility to convert snake_case to camelCase
export function toCamelCase(str: string): string {
  return str.replace(/_([a-z])/g, (_, letter) => letter.toUpperCase());
}

// Recursive function to convert all keys in an object or array
export function keysToCamelCase(input: any): any {
  if (Array.isArray(input)) {
    return input.map(keysToCamelCase);
  } else if (input !== null && typeof input === 'object') {
    return Object.fromEntries(
      Object.entries(input).map(([key, value]) => [
        toCamelCase(key),
        keysToCamelCase(value),
      ])
    );
  } else {
    return input;
  }
}

export function getDefaultTitle (
  selectedVariables: string[],
  usingSentTitle: boolean,
  t: (key: string) => string
): string | null {
  if (!selectedVariables.length || usingSentTitle) return null;
  return t(`variables.${selectedVariables.join('_')}`);
};

export function getErrorKey(error: Error): string {
  if (error instanceof Error) {
    return error.message;
  }
  return 'error.unexpected_error';
}

// Convert labels that potentially do not have different translation (such as proper nouns), so it is
// better to only return it with the first letter capitalized if there is no available translation.
export function convertLabel(label: string) {
  const { t } = useTranslation();
  const translatedLabel = t(`labels.${label}`, {defaultValue: label});
  return translatedLabel.charAt(0).toUpperCase() + translatedLabel.slice(1);
}

export function convertVariable(label: string) {
  const { t } = useTranslation();
  const translatedLabel = t(`variables.${label}`, {defaultValue: label});
  return translatedLabel.charAt(0).toUpperCase() + translatedLabel.slice(1);
}
