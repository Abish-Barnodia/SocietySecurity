// ponytail: only fall back to :5000 in local dev; production builds fall back to the hosted API
export const API_BASE =
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.DEV
    ? `http://${window.location.hostname}:5000/api/v1`
    : 'https://societysecurity.onrender.com/api/v1');
