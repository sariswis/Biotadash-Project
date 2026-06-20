import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectLabel,
  SelectTrigger,
  SelectValue,
} from "~/components/ui/select"
import { useTranslation } from "react-i18next";
import { convertLabel } from "~/lib/utils";

interface VariableSelectProps {
  readonly selectedVariable: string;
  readonly setSelectedVariable: (variable: string) => void;
  readonly availableVariables: string[];
  readonly inputLabel: string;
}

export default function VariableSelect({selectedVariable, setSelectedVariable, availableVariables, inputLabel}: VariableSelectProps) {
    const { t } = useTranslation();
    return (
    <div className="m-2 flex items-center space-x-3">
      <span className="text-sm text-semi-muted">{convertLabel(inputLabel)}</span>
      <Select
        value={selectedVariable}
        onValueChange={(value) => setSelectedVariable(value)}
      >
      <SelectTrigger>
        <SelectValue placeholder={t("labels.select_variable")} />
      </SelectTrigger>
      <SelectContent>
        <SelectGroup>
          <SelectLabel>{t("labels.variables")}</SelectLabel>
          {availableVariables.map((variable, i) => (
            <SelectItem key={i} value={variable}>
              {t(`variables.${variable}`)}
            </SelectItem>
          ))}
        </SelectGroup>
      </SelectContent>
      </Select>
    </div>
    );
}