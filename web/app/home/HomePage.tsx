import { useState } from 'react';
import { useTranslation } from "react-i18next";
import { Link, useNavigate } from "react-router";
import { useAuth } from '../auth/AuthProvider';
import { restoreDatabase } from '../lib/database.service';
import { getErrorKey } from '~/lib/utils';

export default function HomePage() {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const { signOut } = useAuth();

  const [isLoadingDatabaseRestore, setIsLoadingDatabaseRestore] = useState(false);
  const [databaseRestoreMessage, setDatabaseRestoreMessage] = useState<string | null>(null);
  const [databaseRestoreError, setDatabaseRestoreError] = useState<string | null>(null);

  const [isLoadingLogOut, setIsLoadingLogOut] = useState(false);

  const handleDatabaseRestore = async () => {
    try {
      setIsLoadingDatabaseRestore(true);
      setDatabaseRestoreMessage(null);
      setDatabaseRestoreError(null);

      await restoreDatabase();

      setDatabaseRestoreMessage('home.database_restore_success');
    } catch (error) {
      setDatabaseRestoreError(getErrorKey(error as Error));
    } finally {
      setIsLoadingDatabaseRestore(false);
    }
  }

  const handleLogout = async () => {
      setIsLoadingLogOut(true);

      try {
        await signOut();
      } catch (error) {
      } finally {
        setIsLoadingLogOut(false);
        navigate('/');
      }
  }

  return (
    <div className="flex flex-col flex-grow items-center justify-center space-y-5 p-8">
      <h1 className="text-3xl font-bold mb-8">
        {t('home.welcome')}
      </h1>

      <Link 
        to="/dashboard/demographics" 
        className="px-6 py-3 bg-emerald-700 text-white rounded-lg hover:bg-emerald-800 transition-colors shadow-md"
      >
        {t('home.go_to_dashboard')}
      </Link>

      <button
        className="px-6 py-3 bg-sky-700 text-white rounded-lg hover:bg-sky-800 transition-colors shadow-md"
        disabled={isLoadingDatabaseRestore}
        onClick={handleDatabaseRestore}
      >
        {isLoadingDatabaseRestore ? t('home.restoring_database') : t('home.restore_database')}
      </button>

      {databaseRestoreMessage && (
        <p className="mt-4 text-success text-center">
          {t(databaseRestoreMessage)}
        </p>
      )}

      {databaseRestoreError && (
        <p className="mt-4 text-danger text-center">
          {t(databaseRestoreError)}
        </p>
      )}

      <button
        className="px-6 py-3 bg-red-700 text-white rounded-lg hover:bg-red-800 transition-colors shadow-md"
        disabled={isLoadingLogOut}
        onClick={handleLogout}
      >
        {isLoadingLogOut ? t('home.logging_out') : t('home.log_out')}
      </button>

    </div>
  );
}
