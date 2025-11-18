/**
 * Conversation and messaging service.
 */
import api from './api';

const conversationService = {
  // Dashboard conversation management
  getConversations: async (filters = {}) => {
    const response = await api.get('/conversations/', { params: filters });
    return response.data;
  },

  getConversation: async (conversationId) => {
    const response = await api.get(`/conversations/${conversationId}/`);
    return response.data;
  },

  updateConversation: async (conversationId, data) => {
    const response = await api.patch(`/conversations/${conversationId}/`, data);
    return response.data;
  },

  escalateConversation: async (conversationId) => {
    const response = await api.post(`/conversations/${conversationId}/escalate/`);
    return response.data;
  },

  resolveConversation: async (conversationId) => {
    const response = await api.post(`/conversations/${conversationId}/resolve/`);
    return response.data;
  },

  // Customer-facing chat operations (no auth required)
  startChat: async (apiKey, customerData) => {
    const response = await api.post(
      '/conversations/start/',
      {
        api_key: apiKey,
        ...customerData,
      },
      {
        headers: {
          'X-API-Key': apiKey,
        },
      }
    );
    return response.data;
  },

  sendMessage: async (conversationId, message) => {
    const response = await api.post('/conversations/message/', {
      conversation_id: conversationId,
      message,
    });
    return response.data;
  },

  getChatHistory: async (conversationId) => {
    const response = await api.get(`/conversations/history/${conversationId}/`);
    return response.data;
  },
};

export default conversationService;
