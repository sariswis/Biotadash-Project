import { api } from './axios.config';

const baseURL = 'database';

export const restoreDatabase = async () => {
  try {
    await api.post(`${baseURL}/restore`, null, { params: { confirm: 'yes' } });
  } catch (error: any) {
    if (error.response?.status === 403) {
      throw new Error('error.forbidden_action');
    }
    throw new Error('error.failed_to_restore_database');
  }
};
