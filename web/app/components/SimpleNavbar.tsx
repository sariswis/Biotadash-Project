import { Link } from "react-router";
import LanguageSwitcher from './LanguageSwitcher';

export default function SimpleNavbar() {
  return (
    <nav className="flex items-center justify-between px-16 py-5">
      <Link to="/" className="flex items-center space-x-2 font-bold text-xl">
        <img src="/favicon.ico" alt="Logo" className="h-10 w-10" />
        <h2 className="ml-3">BiotaDash</h2>
      </Link>

      <LanguageSwitcher mainColor="black" hoverColor="gray-800" />
    </nav>
  );
}