import { NavLink, Outlet } from "react-router";
import { useTranslation } from "react-i18next";
import { ArrowLeft } from 'lucide-react';

export default function DashboardLayout() {
  const { t } = useTranslation();
  return (
    <div className="flex flex-col flex-grow bg-white">
      <div className="p-2 shadow-md flex space-x-4">
        <NavLink
          to="/home"
          className="px-4 py-2 rounded-t-lg text-gray-600 hover:text-black flex items-center space-x-2"
        >
          <ArrowLeft />
        </NavLink>
        <NavLink
          to="demographics"
          className={({ isActive }) =>
            `px-4 py-2 rounded-t-lg ${isActive ? "bg-orange-700 text-white font-semibold" : "text-gray-600"}`
          }
        >
          {t('dashboard.demographic')}
        </NavLink>
        <NavLink
          to="clinical"
          className={({ isActive }) =>
            `px-4 py-2 rounded-t-lg ${isActive ? "bg-sky-700 text-white font-semibold" : "text-gray-600"}`
          }
        >
          {t('dashboard.clinical')}
        </NavLink>
        <NavLink
          to="microorganisms"
          className={({ isActive }) =>
            `px-4 py-2 rounded-t-lg ${isActive ? "bg-emerald-700 text-white font-semibold" : "text-gray-600"}`
          }
        >
          {t('dashboard.microorganisms')}
        </NavLink>
      </div>
      
      <Outlet />
    </div>
  );
}