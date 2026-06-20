import { useState } from 'react';
import { useTranslation } from 'react-i18next';
import { Link, NavLink } from "react-router";
import LanguageSwitcher from './LanguageSwitcher';

export default function Navbar() {
  const { t } = useTranslation();
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  const toggleMenu = () => {
    setIsMenuOpen(!isMenuOpen);
  };

  return (
    <nav className="bg-gray-800 px-16 py-4">
      <div className="container mx-auto flex justify-between items-center">
        <Link to="/home" className="flex items-center space-x-2 text-white font-bold text-xl">
          <img src="/favicon.ico" alt="Logo" className="h-10 w-10" />
          <h2 className="mr-3 ml-3">BiotaDash</h2>
        </Link>

        {/* Desktop Navigation */}
        <div className="hidden md:flex space-x-6 items-center">
          <NavLink 
            to="/home" 
            className={({ isActive }) => 
              `text-white hover:text-gray-300`
            }
          >
            {t('navbar.home')}
          </NavLink>
          
          <NavLink 
            to="/dashboard" 
            className={({ isActive }) => 
              `text-white hover:text-gray-300`
            }
          >
            {t('navbar.dashboard')}
          </NavLink>
          
          <LanguageSwitcher />
        </div>

        {/* Mobile Menu Button */}
        <div className="md:hidden items-center">
          <button
            onClick={toggleMenu}
            className="text-white focus:outline-none"
          >
            <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              {isMenuOpen ? (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
              ) : (
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
              )}
            </svg>
          </button>
        </div>
      </div>

      {/* Mobile Menu */}
      {isMenuOpen && (
        <div className="md:hidden bg-gray-700 p-4 mt-2 items-center">
          <div className="flex flex-col space-y-4">
            <Link to="/home" className="text-white hover:text-gray-300" onClick={() => setIsMenuOpen(false)}>
              {t('navbar.home')}
            </Link>
            
            <Link to="/about" className="text-white hover:text-gray-300" onClick={() => setIsMenuOpen(false)}>
              {t('navbar.about')}
            </Link>
            
            <Link to="/dashboards" className="text-white hover:text-gray-300" onClick={() => setIsMenuOpen(false)}>
              {t('navbar.dashboards')}
            </Link>
            
            <LanguageSwitcher />
          </div>
        </div>
      )}
    </nav>
  );
}