import { useState, useEffect } from 'react';
import { useStore } from '../context/StoreContext';
import analyticsService from '../services/analyticsService';
import Navbar from '../components/common/Navbar';
import Sidebar from '../components/common/Sidebar';
import LoadingSpinner from '../components/common/LoadingSpinner';
import MetricsCard from '../components/dashboard/MetricsCard';

const Analytics = () => {
  const { selectedStore } = useStore();
  const [overview, setOverview] = useState(null);
  const [sentiment, setSentiment] = useState(null);
  const [topIssues, setTopIssues] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadAnalytics = async () => {
      if (!selectedStore) return;

      setLoading(true);
      try {
        const [overviewData, sentimentData, issuesData] = await Promise.all([
          analyticsService.getOverview(selectedStore.id),
          analyticsService.getSentimentAnalysis(selectedStore.id),
          analyticsService.getTopIssues(selectedStore.id),
        ]);
        setOverview(overviewData);
        setSentiment(sentimentData);
        setTopIssues(issuesData.results || issuesData || []);
      } catch (error) {
        console.error('Failed to load analytics:', error);
      } finally {
        setLoading(false);
      }
    };

    loadAnalytics();
  }, [selectedStore]);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="flex">
          <Sidebar />
          <div className="flex-1">
            <LoadingSpinner message="Loading analytics..." />
          </div>
        </div>
      </div>
    );
  }

  const resolutionRate = overview?.total_conversations
    ? ((overview.ai_resolved / overview.total_conversations) * 100).toFixed(1)
    : 0;

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="flex">
        <Sidebar />
        <main className="flex-1 p-8">
          <div className="max-w-7xl mx-auto">
            <h1 className="text-3xl font-bold text-gray-900 mb-8">Analytics</h1>

            {/* Key Metrics */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
              <MetricsCard
                title="Total Conversations"
                value={overview?.total_conversations || 0}
                icon="💬"
                color="blue"
              />
              <MetricsCard
                title="AI Resolution Rate"
                value={`${resolutionRate}%`}
                icon="🎯"
                color="green"
              />
              <MetricsCard
                title="Avg Response Time"
                value={`${overview?.avg_response_time || 0}s`}
                icon="⚡"
                color="blue"
              />
              <MetricsCard
                title="Customer Satisfaction"
                value={`${(overview?.customer_satisfaction || 0).toFixed(1)}/5.0`}
                icon="⭐"
                color="green"
              />
            </div>

            {/* Sentiment Analysis */}
            <div className="bg-white rounded-lg shadow p-6 mb-8">
              <h2 className="text-xl font-semibold text-gray-900 mb-6">
                Sentiment Distribution
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="text-center">
                  <div className="text-5xl mb-2">😊</div>
                  <p className="text-2xl font-bold text-green-600">
                    {sentiment?.positive || 0}
                  </p>
                  <p className="text-sm text-gray-600">Positive</p>
                </div>
                <div className="text-center">
                  <div className="text-5xl mb-2">😐</div>
                  <p className="text-2xl font-bold text-gray-600">
                    {sentiment?.neutral || 0}
                  </p>
                  <p className="text-sm text-gray-600">Neutral</p>
                </div>
                <div className="text-center">
                  <div className="text-5xl mb-2">😟</div>
                  <p className="text-2xl font-bold text-red-600">
                    {sentiment?.negative || 0}
                  </p>
                  <p className="text-sm text-gray-600">Negative</p>
                </div>
              </div>

              {/* Sentiment Bar Chart */}
              <div className="mt-6">
                <div className="flex items-center space-x-2">
                  <div
                    className="bg-green-500 h-8 rounded-l"
                    style={{
                      width: `${
                        ((sentiment?.positive || 0) /
                          ((sentiment?.positive || 0) +
                            (sentiment?.neutral || 0) +
                            (sentiment?.negative || 0) || 1)) *
                        100
                      }%`,
                    }}
                  ></div>
                  <div
                    className="bg-gray-400 h-8"
                    style={{
                      width: `${
                        ((sentiment?.neutral || 0) /
                          ((sentiment?.positive || 0) +
                            (sentiment?.neutral || 0) +
                            (sentiment?.negative || 0) || 1)) *
                        100
                      }%`,
                    }}
                  ></div>
                  <div
                    className="bg-red-500 h-8 rounded-r"
                    style={{
                      width: `${
                        ((sentiment?.negative || 0) /
                          ((sentiment?.positive || 0) +
                            (sentiment?.neutral || 0) +
                            (sentiment?.negative || 0) || 1)) *
                        100
                      }%`,
                    }}
                  ></div>
                </div>
              </div>
            </div>

            {/* Top Issues */}
            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-6">
                Top Customer Issues
              </h2>
              {topIssues.length === 0 ? (
                <p className="text-center text-gray-500 py-8">No data available</p>
              ) : (
                <div className="space-y-4">
                  {topIssues.slice(0, 10).map((issue, index) => (
                    <div key={index}>
                      <div className="flex justify-between items-center mb-1">
                        <span className="text-sm font-medium text-gray-700">
                          {issue.topic || issue.category || `Issue #${index + 1}`}
                        </span>
                        <span className="text-sm text-gray-600">
                          {issue.count || 0} occurrences
                        </span>
                      </div>
                      <div className="w-full bg-gray-200 rounded-full h-2">
                        <div
                          className="bg-blue-600 h-2 rounded-full"
                          style={{
                            width: `${
                              ((issue.count || 0) / (topIssues[0]?.count || 1)) * 100
                            }%`,
                          }}
                        ></div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};

export default Analytics;
