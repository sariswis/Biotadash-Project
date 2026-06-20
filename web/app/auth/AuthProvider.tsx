import React, {
  createContext,
  useContext,
  useEffect,
  useState,
} from "react";

import {
  logIn as doLogin,
  logOut as doLogout,
  checkAuth as doCheckAuth,
  type LoginResponse,
} from "../lib/users.service";

interface AuthContextData {
  user: string | null;
  loading: boolean;
  signIn: (username: string, password: string) => Promise<void>;
  signOut: () => void;
}

const AuthContext = createContext<AuthContextData>({} as any);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({
  children,
}) => {
  const [user, setUser] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  // On mount: try to restore session (refresh-token)
  useEffect(() => {
    Promise.resolve()
      .then(() => {
        if (typeof doCheckAuth !== "function") {
          console.error("checkAuth is NOT a function");
          return false;
        }
        return doCheckAuth();
      })
      .then((isAuth) => {
        if (isAuth) {
          setUser("‹logged›");
        }
      })
      .catch((err) => {
        console.error("Error in checkAuth():", err);
      })
      .finally(() => {
        setLoading(false);
      });
  }, []);

  const signIn = async (username: string, password: string) => {
    setLoading(true);
    try {
      const data: LoginResponse = await doLogin(username, password);
      setUser(data.username);
    } catch (err) {
      // propagate the error so the component can display it
      throw err;
    } finally {
      setLoading(false);
    }
  };

  const signOut = () => {
    doLogout();
    setUser(null);
  };

  return (
    <AuthContext.Provider
      value={{ user, loading, signIn, signOut }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
