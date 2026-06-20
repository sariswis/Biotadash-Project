import {
  type RouteConfig,
  route,
  index,
  layout,
} from "@react-router/dev/routes";

export default [
  // Public routes
  index("pages/Landing.tsx"),
  route("about", "pages/About.tsx"),
  
  // Auth routes
  layout("./components/Layout.tsx", [
    route("log-in", "./auth/Log-In.tsx"),
    route("sign-up", "./auth/Sign-Up.tsx"),
  ]),
  
  // Protected Layout (requires authentication)
  layout("./components/ProtectedLayout.tsx", [
    route("home", "./home/HomePage.tsx"),
    
    route("dashboard", "./dashboards/DashboardLayout.tsx", [
      // Redirect to demographic dashboard by default
      index("./dashboards/DashboardRedirect.tsx"),
      route("demographics", "./dashboards/DemographicDashboard.tsx"),
      route("clinical", "./dashboards/ClinicalDashboard.tsx"),
      route("microorganisms", "./dashboards/MicroorganismsDashboard.tsx"),
    ]),
  ]),
] satisfies RouteConfig;