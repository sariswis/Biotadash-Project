import { Outlet, Navigate } from 'react-router';
import { SpinnerCircular } from 'spinners-react';
import Navbar from './Navbar';
import Footer from './Footer';
import { useAuth } from '../auth/AuthProvider';

export default function ProtectedLayout() {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div className="fixed inset-0 flex items-center justify-center pointer-events-none">
        <SpinnerCircular size={100} thickness={100} color="#047857" />
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/log-in" replace />;
  }

  return (
    <div className="flex flex-col min-h-screen">
      <Navbar />
      <Outlet />
      <Footer />
    </div>
  );
}