import { Outlet } from "react-router";
import SimpleNavbar from "./SimpleNavbar";
import SimpleFooter from "./SimpleFooter";

export default function Layout() {
  return (
    <div className="flex flex-col min-h-screen">
      <SimpleNavbar />
      <Outlet />
      <SimpleFooter />
    </div>
  );
}