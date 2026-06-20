import { useState, useRef, useEffect } from "react";
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectLabel,
  SelectTrigger,
  SelectValue,
} from "~/components/ui/select"
import { useTranslation } from "react-i18next";
import { useNavigate } from "react-router";
import { getAllAvailableRoles, signUp } from "../lib/users.service";
import { SpinnerCircular } from "spinners-react/lib/esm/SpinnerCircular";
import { getErrorKey } from "../lib/utils";

export default function SignUp() {
  const { t } = useTranslation();
  const navigate = useNavigate();

  const [availableRoles, setAvailableRoles] = useState<string[]>([]);
  const [isLoadingRoles, setIsLoadingRoles] = useState(true);

  const [username, setUsername] = useState("");
  const [role, setRole] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [isLoadingForm, setIsLoadingForm] = useState(false);

  const usernameRef = useRef<HTMLInputElement>(null);
  const passwordRef = useRef<HTMLInputElement>(null);
  const confirmPasswordRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    fetchRoles();
  }, [t]);

  useEffect(() => {
    updateValidationMessages();
  }, [t]);


  const fetchRoles = async () => {
    try {
      setIsLoadingRoles(true);
      const roles = await getAllAvailableRoles();
      setAvailableRoles(roles);
      setRole(roles[0] || "");
    } catch (error) {
      setError(getErrorKey(error as Error));;
    } finally {
      setIsLoadingRoles(false);
    }
  };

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

    if (confirmPasswordRef.current) {
      confirmPasswordRef.current.setCustomValidity('');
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
    setIsLoadingForm(true);
    setError(null);

    if (!username.trim()) {
      usernameRef.current?.setCustomValidity(t('error.username_required'));
      usernameRef.current?.reportValidity();
      setIsLoadingForm(false);
      return;
    }

    if (!role.trim()) {
      setError('error.failed_to_fetch_roles');
      setIsLoadingForm(false);
      return;
    }

    if (!password.trim()) {
      passwordRef.current?.setCustomValidity(t('error.password_required'));
      passwordRef.current?.reportValidity();
      setIsLoadingForm(false);
      return;
    }

    if (password !== confirmPassword) {
      confirmPasswordRef.current?.setCustomValidity(t('error.passwords_mismatch'));
      confirmPasswordRef.current?.reportValidity();
      setIsLoadingForm(false);
      return;
    }

    try {
      const data = await signUp(username, role, password);
      setUsername("");
      setAvailableRoles([]);
      setRole("");
      setPassword("");
      setConfirmPassword("");
      navigate("/log-in");
    } catch (error) {
      setError(getErrorKey(error as Error));
    } finally {
      setIsLoadingForm(false);
    }
  };

  return (
    <div className="flex items-center justify-center py-3">
      <form
        onSubmit={handleSubmit}
        className="bg-white p-8 rounded-2xl shadow-md w-full max-w-sm"
      >
      <h2 className="text-2xl font-semibold mb-6 text-center">
        {t('sign_up.sign_up')}
      </h2>

      <div className="mb-4">
        <label className="block text-gray-700 mb-1" htmlFor="username">
        {t('sign_up.username')}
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
          disabled={isLoadingForm}
          required
        />
      </div>

      <div className="mb-4">
        <label className="block text-gray-700 mb-1" htmlFor="role">
        {t('sign_up.role')}
        </label>
        {!isLoadingRoles ? (
          <Select
            value={role}
            onValueChange={(value) => setRole(value)}
          >
          <SelectTrigger className="w-full border rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400">
            <SelectValue placeholder={t("labels.select_role")} />
          </SelectTrigger>
          <SelectContent>
            <SelectGroup>
              <SelectLabel>{t("labels.roles")}</SelectLabel>
              {availableRoles.map((role, i) => (
                <SelectItem key={i} value={role}>
                  {t(`roles.${role}`)}
                </SelectItem>
              ))}
            </SelectGroup>
          </SelectContent>
          </Select>
        ) : (
          <div className="flex items-center justify-center pointer-events-none">
            <SpinnerCircular size={50} thickness={100} color="#047857" />
          </div>
        )}
      </div>

      <div className="mb-4">
        <label className="block text-gray-700 mb-1" htmlFor="password">
        {t('sign_up.password')}
        </label>
        <input
          ref={passwordRef}
          autoComplete="new-password"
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
          disabled={isLoadingForm}
          required
        />
      </div>

      <div className="mb-6">
        <label className="block text-gray-700 mb-1" htmlFor="confirmPassword">
        {t('sign_up.confirm_password')}
        </label>
        <input
          ref={confirmPasswordRef}
          autoComplete="new-password"
          id="confirmPassword"
          name="confirmPassword"
          type="password"
          className="w-full px-4 py-2 border rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-400"
          value={confirmPassword}
          onChange={e => {
            setConfirmPassword(e.target.value);
            confirmPasswordRef.current?.setCustomValidity('');
          }}
          disabled={isLoadingForm}
          required
        />
      </div>

      <button
        type="submit"
        disabled={isLoadingForm}
        className={`w-full py-2 rounded-xl transition-colors ${
        isLoadingForm
          ? 'bg-gray-400 cursor-not-allowed'
          : 'bg-emerald-700 hover:bg-emerald-800'
        } text-white`}
      >
        {isLoadingForm ? t('sign_up.signing_up') : t('sign_up.sign_up')}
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
