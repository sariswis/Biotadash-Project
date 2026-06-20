import { api, normalApi } from './axios.config';
import type { JsonData } from './types';

export interface LoginResponse {
  username: string;
  token_type: 'bearer';
}

const baseURL = 'users';

export async function getAllAvailableRoles(): Promise<string[]> {
  try {
    const res = await normalApi.get(`${baseURL}/roles`);
    return res.data;
  } catch (error) {
    throw new Error('error.failed_to_fetch_roles');
  }
}

export const signUp = async (
  username: string,
  role: string,
  password: string,
): Promise<JsonData> => {

  try {
    const res = await normalApi.post(`${baseURL}/sign-up`, 
      {
        username,
        role,
        password,
      }
    );
    return res.data;
  } catch (error) {
    throw new Error('error.sign_up_failed');
  }

};

export async function logIn(
  username: string,
  password: string,
): Promise<LoginResponse> {

  try {
    const res = await normalApi.post<LoginResponse>(`${baseURL}/login`, 
      {
        username,
        password,
      }
    );

    return res.data;
  } catch (error: any) {
    if (error.response?.status === 401) {
      throw new Error('error.invalid_credentials');
    }
    throw new Error('error.log_in_failed');
  }
  
};

export async function logOut(): Promise<void> {
  try {
    await normalApi.post(`${baseURL}/logout`);
  } catch (error: any) {
    console.error('Error during logout:', error);
  }
};

export async function checkAuth(): Promise<boolean> {
  try {
    await api.post(`${baseURL}/refresh-token`);
    return true;
  } catch {
    return false;
  }
}