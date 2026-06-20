import { Navigate } from "react-router";

export default function DashboardRedirect() {
  // Redirect to the demographic dashboard by default
  return <Navigate to="demographics" replace />;
}