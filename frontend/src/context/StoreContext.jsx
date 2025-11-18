/**
 * Store Context Provider
 */
import { createContext, useState, useContext, useEffect } from 'react';
import storeService from '../services/storeService';

const StoreContext = createContext(null);

export const StoreProvider = ({ children }) => {
  const [stores, setStores] = useState([]);
  const [selectedStore, setSelectedStore] = useState(null);
  const [loading, setLoading] = useState(true);

  const loadStores = async () => {
    try {
      setLoading(true);
      const data = await storeService.getStores();
      setStores(data.results || data);

      // Auto-select first store if available
      if ((data.results || data).length > 0 && !selectedStore) {
        setSelectedStore((data.results || data)[0]);
      }
    } catch (error) {
      console.error('Failed to load stores:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadStores();
  }, []);

  const value = {
    stores,
    selectedStore,
    setSelectedStore,
    loading,
    refreshStores: loadStores,
  };

  return <StoreContext.Provider value={value}>{children}</StoreContext.Provider>;
};

export const useStore = () => {
  const context = useContext(StoreContext);
  if (!context) {
    throw new Error('useStore must be used within StoreProvider');
  }
  return context;
};

export default StoreContext;
