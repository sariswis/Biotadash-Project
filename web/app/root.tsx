import { 
  isRouteErrorResponse, 
  Links, 
  Meta, 
  Outlet, 
  Scripts, 
  ScrollRestoration 
} from "react-router";
import type { Route } from "./+types/root";
import "./app.css";
import '../i18n';
import { useTranslation } from "react-i18next";
import { AuthProvider } from "./auth/AuthProvider";

export const links: Route.LinksFunction = () => [
  { rel: "preconnect", href: "https://fonts.googleapis.com" },
  {
    rel: "preconnect",
    href: "https://fonts.gstatic.com",
    crossOrigin: "anonymous",
  },
  {
    rel: "stylesheet",
    href: "https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap",
  },
];

export function Layout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <meta charSet="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <Meta />
        <Links />
      </head>
      <body>
        {children}
        <ScrollRestoration />
        <Scripts />
      </body>
    </html>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <Outlet />
    </AuthProvider>
  );
}

export function ErrorBoundary({ error }: Route.ErrorBoundaryProps) {
  const { t } = useTranslation();
  let message = t('error.oops');
  let details = t('error.unexpected_error');
  let details2;
  let stack: string | undefined;

  if (isRouteErrorResponse(error)) {
    message = error.status === 404 ? t('error.page_not_found') : t('error.something_went_wrong');
    details =
      error.status === 404
        ? t('error.page_not_found_details')
        : error.statusText || details;
    details2 =
    error.status === 404
        ? t('error.page_not_found_check')
        : t('error.try_refresh');
  } else if (import.meta.env.DEV && error && error instanceof Error) {
    details = error.message;
    stack = error.stack;
  }

  return (
    <main className="container mx-auto flex min-h-screen flex-col items-center justify-center p-4 text-center">
      <img 
        className="h-50"
        src="/sad-bacteria.jpg" 
        alt="Sad bacteria" 
      />
      <h1 className="mb-7 text-4xl font-bold text-primary md:text-5xl">
        {message}
      </h1>
      <p className="mb-6 text-lg text-semi-muted md:text-xl">
        {details}
      </p>
      <p className="mb-6 text-lg text-semi-muted md:text-xl">
        {details2}
      </p>
      {stack && (
        <pre className="w-full max-w-2xl overflow-x-auto rounded-lg bg-slate-50 p-4 text-sm text-foreground">
          <code>{stack}</code>
        </pre>
      )}
    </main>
  );
}
