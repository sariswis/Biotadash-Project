import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';
import translationEN from './locales/en.json';
import translationES from './locales/es.json';

const resources = {
    en: { translation: translationEN },
    es: { translation: translationES }
};

const detectionOptions = {
    order: ['localStorage', 'navigator', 'sessionStorage', 'htmlTag'],
    lookupQuerystring: 'lng',
    lookupLocalStorage: 'i18nextLng',
    lookupSessionStorage: 'i18nextLng',
    caches: ['localStorage', 'sessionStorage'],
};

i18n
    .use(LanguageDetector)
    .use(initReactI18next)
    .init({
        resources,
        detection: detectionOptions,
        fallbackLng: 'en',
        debug: true,
        supportedLngs: ['en', 'es'],
        nonExplicitSupportedLngs: true,
    });

export default i18n;