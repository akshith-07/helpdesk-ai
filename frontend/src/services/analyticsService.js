/**
 * Analytics and metrics service.
 */
import api from './api';

const analyticsService = {
  getOverview: async (storeId) => {
    const response = await api.get('/analytics/overview/', {
      params: { store: storeId },
    });
    return response.data;
  },

  getTrends: async (storeId, startDate, endDate) => {
    const response = await api.get('/analytics/trends/', {
      params: {
        store: storeId,
        start_date: startDate,
        end_date: endDate,
      },
    });
    return response.data;
  },

  getSentimentAnalysis: async (storeId) => {
    const response = await api.get('/analytics/sentiment/', {
      params: { store: storeId },
    });
    return response.data;
  },

  getTopIssues: async (storeId) => {
    const response = await api.get('/analytics/top-issues/', {
      params: { store: storeId },
    });
    return response.data;
  },
};

export default analyticsService;
