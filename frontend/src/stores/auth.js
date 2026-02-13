import { defineStore } from 'pinia';
import api from '../api/axios';

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: null,
        token: localStorage.getItem('token') || null,
        isAuthenticated: !!localStorage.getItem('token'),
    }),
    actions: {
        async login(username, password) {
            try {
                const response = await api.post('/users/login/', { username, password });
                this.token = response.data.token;
                this.user = response.data.user;
                this.isAuthenticated = true;
                localStorage.setItem('token', this.token);
                return true;
            } catch (error) {
                console.error('Login failed:', error);
                return false;
            }
        },
        async signup(userData) {
            try {
                const response = await api.post('/users/signup/', userData);
                this.token = response.data.token;
                this.user = response.data.user;
                this.isAuthenticated = true;
                localStorage.setItem('token', this.token);
                return true;
            } catch (error) {
                console.error('Signup failed:', error);
                return false;
            }
        },
        async fetchUser() {
            if (!this.token) return;
            try {
                const response = await api.get('/users/me/');
                this.user = response.data;
            } catch (error) {
                console.error('Fetch user failed:', error);
                this.logout();
            }
        },
        logout() {
            this.token = null;
            this.user = null;
            this.isAuthenticated = false;
            localStorage.removeItem('token');
        }
    },
});
