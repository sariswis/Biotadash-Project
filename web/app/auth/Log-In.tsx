import { useState, useRef, useEffect } from "react";
import { useNavigate } from "react-router";
import { useTranslation } from "react-i18next";
import { useAuth } from '../auth/AuthProvider';
import { getErrorKey } from "~/lib/utils";

export default function LogIn() {
  const navigate = useNavigate();
  const { t } = useTranslation();
  const { signIn } = useAuth();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  // Refs for form inputs to access DOM validation
  const usernameRef = useRef<HTMLInputElement>(null);
  const passwordRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    updateValidationMessages();
  }, [t]);

  const updateValidationMessages = () => {
    if (usernameRef.current) {
      usernameRef.current.setCustomValidity('');
      if (usernameRef.current.validity.valueMissing) {
        usernameRef.current.setCustomValidity(t('error.username_required'));
      }
    }
    
    if (passwordRef.current) {
      passwordRef.current.setCustomValidity('');
      if (passwordRef.current.validity.valueMissing) {
        passwordRef.current.setCustomValidity(t('error.password_required'));
      }
    }
  };

  const handleInvalid = (e: React.InvalidEvent<HTMLInputElement>) => {
    const input = e.target;
    if (input.validity.valueMissing) {
      if (input.name === 'username') {
        input.setCustomValidity(t('error.username_required'));
      } else if (input.name === 'password') {
        input.setCustomValidity(t('error.password_required'));
      }
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError(null);
    
    // Manually validate before submission
    if (!username.trim()) {
      usernameRef.current?.setCustomValidity(t('error.username_required'));
      usernameRef.current?.reportValidity();
      setIsLoading(false);
      return;
    }
    
    if (!password.trim()) {
      passwordRef.current?.setCustomValidity(t('error.password_required'));
      passwordRef.current?.reportValidity();
      setIsLoading(false);
      return;
    }
    
    try {
      await signIn(username, password);
      navigate("/home", { replace: true });
    } catch (error) {
      setError(getErrorKey(error as Error));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex items-center justify-center py-3">
      <form
        onSubmit={handleSubmit}
        className="bg-white p-8 rounded-2xl shadow-md w-full max-w-sm"
      >
        <h2 className="text-2xl font-semibold mb-6 text-center">
          {t('log_in.log_in')}
        </h2>

        <div className="mb-4">
          <label className="block text-gray-700 mb-1" htmlFor="username">
            {t('log_in.username')}
          </label>
          <input
            ref={usernameRef}
            autoComplete="username"
            id="username"
            name="username"
            type="text"
            className="w-full px-4 py-2 border rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400"
            value={username}
            onChange={e => {
                setUsername(e.target.value);
                usernameRef.current?.setCustomValidity('');
            }}
            onInvalid={handleInvalid}
            disabled={isLoading}
            required
          />
        </div>

        <div className="mb-6">
          <label className="block text-gray-700 mb-1" htmlFor="password">
            {t('log_in.password')}
          </label>
          <input
            ref={passwordRef}
            autoComplete="current-password"
            id="password"
            name="password"
            type="password"
            className="w-full px-4 py-2 border rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400"
            value={password}
            onChange={e => {
              setPassword(e.target.value);
              passwordRef.current?.setCustomValidity('');
            }}
            onInvalid={handleInvalid}
            disabled={isLoading}
            required
          />
        </div>

        <button
          type="submit"
          disabled={isLoading}
          className={`w-full py-2 rounded-xl transition-colors ${
            isLoading 
              ? 'bg-gray-400 cursor-not-allowed' 
              : 'bg-emerald-700 hover:bg-emerald-800'
          } text-white`}
        >
          {isLoading ? t('log_in.logging_in') : t('log_in.log_in')}
        </button>

        {error && (
          <p className="mt-4 text-danger text-center">
            {t(error)}
          </p>
        )}
      </form>
    </div>
  );
}