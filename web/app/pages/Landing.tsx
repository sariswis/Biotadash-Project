import { useTranslation } from "react-i18next";
import { Link } from "react-router";

export default function Landing() {
  const { t } = useTranslation();
  
  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-8">
      <img 
        className="h-30"
        src="happy-bacteria-and-gut.jpg" 
        alt="Hapy Bacteria and Gut" 
      />
      <h1 className="text-3xl font-bold mb-3">{t('landing.welcome')}</h1>
      
      <Link 
        to="log-in" 
        className="px-6 py-3 bg-emerald-700 text-white rounded-lg hover:bg-emerald-800 transition-colors shadow-md"
      >
        {t('landing.log_in')}
      </Link>

      <Link 
        to="sign-up"
        className="mt-4 px-6 py-3 bg-slate-50 text-emerald-700 rounded-lg hover:bg-slate-100 transition-colors shadow-md border-1 border-emerald-700"
      >
        {t('landing.sign_up')}
      </Link>

    </div>
  );
}