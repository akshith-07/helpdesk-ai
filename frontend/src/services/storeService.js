/**
 * Store and Knowledge Base service.
 */
import api from './api';

const storeService = {
  // Store operations
  getStores: async () => {
    const response = await api.get('/stores/');
    return response.data;
  },

  getStore: async (storeId) => {
    const response = await api.get(`/stores/${storeId}/`);
    return response.data;
  },

  createStore: async (storeData) => {
    const response = await api.post('/stores/', storeData);
    return response.data;
  },

  updateStore: async (storeId, storeData) => {
    const response = await api.patch(`/stores/${storeId}/`, storeData);
    return response.data;
  },

  deleteStore: async (storeId) => {
    await api.delete(`/stores/${storeId}/`);
  },

  getApiKey: async (storeId) => {
    const response = await api.get(`/stores/${storeId}/api_key/`);
    return response.data;
  },

  // Knowledge Base operations
  getKnowledgeBase: async (storeId) => {
    const response = await api.get('/stores/knowledge/', {
      params: { store: storeId },
    });
    return response.data;
  },

  createKnowledge: async (knowledgeData) => {
    const response = await api.post('/stores/knowledge/', knowledgeData);
    return response.data;
  },

  updateKnowledge: async (knowledgeId, knowledgeData) => {
    const response = await api.patch(`/stores/knowledge/${knowledgeId}/`, knowledgeData);
    return response.data;
  },

  deleteKnowledge: async (knowledgeId) => {
    await api.delete(`/stores/knowledge/${knowledgeId}/`);
  },

  bulkUploadKnowledge: async (storeId, file) => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('store', storeId);

    const response = await api.post('/stores/knowledge/bulk-upload/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },
};

export default storeService;
