import axios from 'axios';
import { jwtDecode } from 'jwt-decode';
import dayjs from 'dayjs';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

let authTokens = localStorage.getItem('authTokens') ? JSON.parse(localStorage.getItem('authTokens')) : null;

const axiosInstance = axios.create({
    baseURL: API_URL,
    headers: { 'Authorization': `Bearer ${authTokens?.access}` }
});

axiosInstance.interceptors.request.use(async req => {
    authTokens = localStorage.getItem('authTokens') ? JSON.parse(localStorage.getItem('authTokens')) : null;

    if (!authTokens) {
        // No tokens, don't add header
        return req;
    }

    req.headers.Authorization = `Bearer ${authTokens.access}`;

    const user = jwtDecode(authTokens.access);
    const isExpired = dayjs.unix(user.exp).diff(dayjs()) < 1;

    if (!isExpired) return req;

    try {
        const response = await axios.post(`${API_URL}/token/refresh/`, {
            refresh: authTokens.refresh
        });

        localStorage.setItem('authTokens', JSON.stringify(response.data));
        req.headers.Authorization = `Bearer ${response.data.access}`;
    } catch (error) {
        // Handle failed refresh (e.g., redirect to login)
        console.error("Token refresh failed", error);
        // Optionally, dispatch a logout event here
        window.location.href = '/login';
    }

    return req;
});


export default axiosInstance;
