import axios from 'axios';
import { logOut } from './users.service';

// Without interceptors
const normalApi = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/',
  withCredentials: true, // to send and receive HTTP-only cookies
});

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/',
  withCredentials: true, // to send and receive HTTP-only cookies
});

// Interceptor for 401 response → attempt to refresh
let isRefreshing = false;
let failedQueue: {
  resolve: (value?: unknown) => void;
  reject: (error: any) => void;
}[] = [];

const processQueue = (error: any, tokenAvailable = false) => {
  failedQueue.forEach(p => {
    tokenAvailable ? p.resolve() : p.reject(error);
  });
  failedQueue = [];
};

api.interceptors.response.use(
  resp => resp,
  err => {
    const originalReq = err.config;
    if (err.response?.status === 401 && !originalReq._retry) {
      if (isRefreshing) {
        return new Promise((resolve, reject) => {
          failedQueue.push({ resolve, reject });
        }).then(() => api(originalReq));
      }
      originalReq._retry = true;
      isRefreshing = true;
      // Call to /refresh-token
      return api.post('users/refresh-token')
        .then(() => {
          isRefreshing = false;
          processQueue(null, true);
          return api(originalReq);
        })
        .catch(error => {
          processQueue(error, false);
          // If refresh fails, log out
          logOut();
          return Promise.reject(error);
        });
    }
    return Promise.reject(err);
  }
);

export { api, normalApi };