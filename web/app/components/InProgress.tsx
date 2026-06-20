import { useTranslation } from "react-i18next";

export function InProgress() {
  const { t } = useTranslation();
  return (
    <main className="container mx-auto flex min-h-screen flex-col items-center justify-center p-4 text-center">
      <h1>{t('status.in_progress')}</h1>
    </main>
  );
}
