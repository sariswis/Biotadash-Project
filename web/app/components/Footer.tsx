import { useTranslation } from "react-i18next";

export default function Footer() {
  const { t } = useTranslation();
  return (
    <footer className="bg-gray-800 text-white py-4 w-full mt-0 w-full">
      <div className="container mx-auto text-center">
        <p>&copy; {new Date().getFullYear()} BiotaDash. {t('footer.footer_text')}.</p>
      </div>
    </footer>
  );
}
