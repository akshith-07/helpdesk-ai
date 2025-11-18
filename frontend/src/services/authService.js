/**
 * Authentication service for user login, registration, and logout.
 */
import api from './api';

const authService = {
  /**
   * Register a new user
   */
  register: async (userData) => {
    try {
      const response = await api.post('/auth/registration/', userData);
      if (response.data.key) {
        localStorage.setItem('authToken', response.data.key);
      }
      return response.data;
    } catch (error) {
      throw error.response?.data || error.message;
    }
  },

  /**
   * Login user
   */
  login: async (credentials) => {
    try {
      const response = await api.post('/auth/login/', credentials);
      if (response.data.key) {
        localStorage.setItem('authToken', response.data.key);
      }
      return response.data;
    } catch (error) {
      throw error.response?.data || error.message;
    }
  },

  /**
   * Logout user
   */
  logout: async () => {
    try {
      await api.post('/auth/logout/');
      localStorage.removeItem('authToken');
    } catch (error) {
      // Always clear token even if API call fails
      localStorage.removeItem('authToken');
      throw error.response?.data || error.message;
    }
  },

  /**
   * Get current user details
   */
  getCurrentUser: async () => {
    try {
      const response = await api.get('/auth/user/');
      return response.data;
    } catch (error) {
      throw error.response?.data || error.message;
    }
  },

  /**
   * Check if user is authenticated
   */
  isAuthenticated: () => {
    return !!localStorage.getItem('authToken');
  },
};

export default authService;
