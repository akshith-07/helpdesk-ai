import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useStore } from '../context/StoreContext';
import analyticsService from '../services/analyticsService';
import conversationService from '../services/conversationService';
import Navbar from '../components/common/Navbar';
import Sidebar from '../components/common/Sidebar';
import MetricsCard from '../components/dashboard/MetricsCard';
import LoadingSpinner from '../components/common/LoadingSpinner';

const Dashboard = () => {
  const { selectedStore } = useStore();
  const [overview, setOverview] = useState(null);
  const [recentConversations, setRecentConversations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      if (!selectedStore) return;

      setLoading(true);
      try {
        const [overviewData, conversationsData] = await Promise.all([
          analyticsService.getOverview(selectedStore.id),
          conversationService.getConversations({ store: selectedStore.id, limit: 5 }),
        ]);
        setOverview(overviewData);
        setRecentConversations(conversationsData.results || conversationsData);
      } catch (error) {
        console.error('Failed to load dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, [selectedStore]);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="flex">
          <Sidebar />
          <div className="flex-1">
            <LoadingSpinner message="Loading dashboard..." />
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 p-8">
          <div className="max-w-7xl mx-auto">
            <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

            {/* Metrics Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
              <MetricsCard
                title="Total Conversations"
                value={overview?.total_conversations || 0}
                icon="💬"
                color="blue"
              />
              <MetricsCard
                title="AI Resolved"
                value={overview?.ai_resolved || 0}
                icon="🤖"
                color="green"
              />
              <MetricsCard
                title="Escalated"
                value={overview?.escalated || 0}
                icon="⚠️"
                color="yellow"
              />
              <MetricsCard
                title="Avg Response Time"
                value={`${overview?.avg_response_time || 0}s`}
                icon="⚡"
                color="blue"
              />
            </div>

            {/* Additional Metrics */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
              <MetricsCard
                title="Customer Satisfaction"
                value={`${(overview?.customer_satisfaction || 0).toFixed(1)}/5.0`}
                icon="⭐"
                color="green"
              />
              <MetricsCard
                title="Avg Sentiment"
                value={(overview?.avg_sentiment || 0).toFixed(2)}
                icon={overview?.avg_sentiment >= 0 ? '😊' : '😟'}
                color={overview?.avg_sentiment >= 0 ? 'green' : 'red'}
              />
            </div>

            {/* Recent Conversations */}
            <div className="bg-white rounded-lg shadow">
              <div className="px-6 py-4 border-b border-gray-200 flex justify-between items-center">
                <h2 className="text-xl font-semibold text-gray-900">Recent Conversations</h2>
                <Link
                  to="/conversations"
                  className="text-sm text-blue-600 hover:text-blue-700 font-medium"
                >
                  View all →
                </Link>
              </div>
              <div className="divide-y divide-gray-200">
                {recentConversations.length === 0 ? (
                  <div className="px-6 py-8 text-center text-gray-500">
                    No conversations yet
                  </div>
                ) : (
                  recentConversations.map((conv) => (
                    <Link
                      key={conv.id}
                      to={`/conversations/${conv.id}`}
                      className="block px-6 py-4 hover:bg-gray-50 transition"
                    >
                      <div className="flex justify-between items-start">
                        <div className="flex-1">
                          <p className="font-medium text-gray-900">{conv.customer_name}</p>
                          <p className="text-sm text-gray-500">{conv.customer_email}</p>
                        </div>
                        <div className="text-right">
                          <span
                            className={`inline-block px-2 py-1 text-xs font-medium rounded ${
                              conv.status === 'resolved'
                                ? 'bg-green-100 text-green-800'
                                : conv.status === 'escalated'
                                ? 'bg-red-100 text-red-800'
                                : 'bg-blue-100 text-blue-800'
                            }`}
                          >
                            {conv.status}
                          </span>
                          <p className="text-xs text-gray-500 mt-1">
                            {new Date(conv.created_at).toLocaleDateString()}
                          </p>
                        </div>
                      </div>
                    </Link>
                  ))
                )}
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};

export default Dashboard;
