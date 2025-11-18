import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useStore } from '../context/StoreContext';
import conversationService from '../services/conversationService';
import Navbar from '../components/common/Navbar';
import Sidebar from '../components/common/Sidebar';
import LoadingSpinner from '../components/common/LoadingSpinner';

const Conversations = () => {
  const { selectedStore } = useStore();
  const [conversations, setConversations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({
    status: '',
    priority: '',
    channel: '',
  });

  useEffect(() => {
    const loadConversations = async () => {
      if (!selectedStore) return;

      setLoading(true);
      try {
        const params = {
          store: selectedStore.id,
          ...Object.fromEntries(
            Object.entries(filters).filter(([_, value]) => value !== '')
          ),
        };
        const data = await conversationService.getConversations(params);
        setConversations(data.results || data);
      } catch (error) {
        console.error('Failed to load conversations:', error);
      } finally {
        setLoading(false);
      }
    };

    loadConversations();
  }, [selectedStore, filters]);

  const getSentimentColor = (sentiment) => {
    if (sentiment >= 0.3) return 'text-green-600';
    if (sentiment <= -0.3) return 'text-red-600';
    return 'text-gray-600';
  };

  const getSentimentEmoji = (sentiment) => {
    if (sentiment >= 0.3) return '😊';
    if (sentiment <= -0.3) return '😟';
    return '😐';
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 p-8">
          <div className="max-w-7xl mx-auto">
            <h1 className="text-3xl font-bold text-gray-900 mb-8">Conversations</h1>

            {/* Filters */}
            <div className="bg-white rounded-lg shadow p-4 mb-6">
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Status
                  </label>
                  <select
                    value={filters.status}
                    onChange={(e) => setFilters({ ...filters, status: e.target.value })}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">All</option>
                    <option value="open">Open</option>
                    <option value="in_progress">In Progress</option>
                    <option value="resolved">Resolved</option>
                    <option value="escalated">Escalated</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Priority
                  </label>
                  <select
                    value={filters.priority}
                    onChange={(e) => setFilters({ ...filters, priority: e.target.value })}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">All</option>
                    <option value="low">Low</option>
                    <option value="medium">Medium</option>
                    <option value="high">High</option>
                    <option value="urgent">Urgent</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Channel
                  </label>
                  <select
                    value={filters.channel}
                    onChange={(e) => setFilters({ ...filters, channel: e.target.value })}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">All</option>
                    <option value="chat">Chat</option>
                    <option value="email">Email</option>
                    <option value="social">Social</option>
                  </select>
                </div>
              </div>
            </div>

            {/* Conversations List */}
            {loading ? (
              <LoadingSpinner message="Loading conversations..." />
            ) : (
              <div className="bg-white rounded-lg shadow overflow-hidden">
                {conversations.length === 0 ? (
                  <div className="text-center py-12 text-gray-500">
                    No conversations found
                  </div>
                ) : (
                  <div className="divide-y divide-gray-200">
                    {conversations.map((conv) => (
                      <Link
                        key={conv.id}
                        to={`/conversations/${conv.id}`}
                        className="block px-6 py-4 hover:bg-gray-50 transition"
                      >
                        <div className="flex items-start justify-between">
                          <div className="flex-1">
                            <div className="flex items-center space-x-3 mb-2">
                              <h3 className="font-semibold text-gray-900">
                                {conv.customer_name}
                              </h3>
                              <span
                                className={`px-2 py-1 text-xs font-medium rounded ${
                                  conv.status === 'resolved'
                                    ? 'bg-green-100 text-green-800'
                                    : conv.status === 'escalated'
                                    ? 'bg-red-100 text-red-800'
                                    : conv.status === 'in_progress'
                                    ? 'bg-yellow-100 text-yellow-800'
                                    : 'bg-blue-100 text-blue-800'
                                }`}
                              >
                                {conv.status.replace('_', ' ')}
                              </span>
                              <span
                                className={`px-2 py-1 text-xs font-medium rounded ${
                                  conv.priority === 'urgent'
                                    ? 'bg-red-100 text-red-800'
                                    : conv.priority === 'high'
                                    ? 'bg-orange-100 text-orange-800'
                                    : 'bg-gray-100 text-gray-800'
                                }`}
                              >
                                {conv.priority}
                              </span>
                            </div>
                            <p className="text-sm text-gray-600">{conv.customer_email}</p>
                            <div className="flex items-center space-x-4 mt-2 text-xs text-gray-500">
                              <span>Channel: {conv.channel}</span>
                              <span>•</span>
                              <span>
                                Created: {new Date(conv.created_at).toLocaleString()}
                              </span>
                            </div>
                          </div>
                          <div className="text-right">
                            <div
                              className={`text-2xl mb-1 ${getSentimentColor(
                                conv.sentiment_score
                              )}`}
                            >
                              {getSentimentEmoji(conv.sentiment_score)}
                            </div>
                            <p className="text-xs text-gray-500">
                              Sentiment: {conv.sentiment_score?.toFixed(2) || 'N/A'}
                            </p>
                          </div>
                        </div>
                      </Link>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        </main>
      </div>
    </div>
  );
};

export default Conversations;
