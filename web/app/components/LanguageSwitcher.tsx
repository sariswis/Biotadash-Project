import { useState, useEffect } from 'react';
import { useTranslation } from 'react-i18next';

interface LanguageSwitcherProps {
  mainColor?: string;
  hoverColor?: string;
}

export default function LanguageSwitcher({ mainColor = 'white', hoverColor = 'gray-300'  }: LanguageSwitcherProps) {
  const { i18n } = useTranslation();

  const languages = [
    { code: 'en', name: 'English' },
    { code: 'es', name: 'Español' }
  ];

  const [currentLanguage, setCurrentLanguage] = useState(
    languages.find(lang => i18n.language.startsWith(lang.code)) || languages[0]
  );

  useEffect(() => {
    setCurrentLanguage(languages.find(lang => i18n.language.startsWith(lang.code)) || languages[0]);
  }, [i18n.language]);

  const toggleLanguage = () => {
    const otherLanguage = languages.find(lang => !i18n.language.startsWith(lang.code));
    if (otherLanguage) {
      i18n.changeLanguage(otherLanguage.code);
    }
  };

  return (
    <button
      onClick={toggleLanguage}
      className={`flex items-center space-x-1 text-${mainColor} hover:text-${hoverColor} focus:outline-none`}
    >
      <svg
        className="w-5 h-5"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
      >
        <path
          strokeLinecap="round"
          strokeLinejoin="round"
          d="M3 5h12M9 3v2m1.048 9.5A18.022 18.022 0 016.412 9m6.088 9h7M11 21l5-10 5 10M12.751 5C11.783 10.77 8.07 15.61 3 18.129"
        />
      </svg>
      <span className="text-sm">{currentLanguage.name}</span>
    </button>
  );
}