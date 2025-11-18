import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import conversationService from '../services/conversationService';
import Navbar from '../components/common/Navbar';
import Sidebar from '../components/common/Sidebar';
import LoadingSpinner from '../components/common/LoadingSpinner';

const ConversationDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [conversation, setConversation] = useState(null);
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadConversation = async () => {
      try {
        const data = await conversationService.getConversation(id);
        setConversation(data);
        setMessages(data.messages || []);
      } catch (error) {
        console.error('Failed to load conversation:', error);
      } finally {
        setLoading(false);
      }
    };

    loadConversation();
  }, [id]);

  const handleEscalate = async () => {
    try {
      await conversationService.escalateConversation(id);
      const updated = await conversationService.getConversation(id);
      setConversation(updated);
      alert('Conversation escalated successfully');
    } catch (error) {
      console.error('Failed to escalate:', error);
      alert('Failed to escalate conversation');
    }
  };

  const handleResolve = async () => {
    try {
      await conversationService.resolveConversation(id);
      const updated = await conversationService.getConversation(id);
      setConversation(updated);
      alert('Conversation resolved successfully');
    } catch (error) {
      console.error('Failed to resolve:', error);
      alert('Failed to resolve conversation');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="flex">
          <Sidebar />
          <div className="flex-1">
            <LoadingSpinner message="Loading conversation..." />
          </div>
        </div>
      </div>
    );
  }

  if (!conversation) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="flex">
          <Sidebar />
          <div className="flex-1 p-8">
            <div className="text-center">
              <p className="text-gray-500">Conversation not found</p>
              <button
                onClick={() => navigate('/conversations')}
                className="mt-4 text-blue-600 hover:text-blue-700"
              >
                Back to Conversations
              </button>
            </div>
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
          <div className="max-w-5xl mx-auto">
            {/* Header */}
            <div className="mb-6">
              <button
                onClick={() => navigate('/conversations')}
                className="text-blue-600 hover:text-blue-700 mb-4"
              >
                ← Back to Conversations
              </button>
              <div className="bg-white rounded-lg shadow p-6">
                <div className="flex justify-between items-start mb-4">
                  <div>
                    <h1 className="text-2xl font-bold text-gray-900">
                      {conversation.customer_name}
                    </h1>
                    <p className="text-gray-600">{conversation.customer_email}</p>
                  </div>
                  <div className="flex space-x-2">
                    {conversation.status !== 'escalated' && (
                      <button
                        onClick={handleEscalate}
                        className="px-4 py-2 bg-yellow-600 text-white rounded-md hover:bg-yellow-700"
                      >
                        Escalate
                      </button>
                    )}
                    {conversation.status !== 'resolved' && (
                      <button
                        onClick={handleResolve}
                        className="px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700"
                      >
                        Resolve
                      </button>
                    )}
                  </div>
                </div>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <span className="text-gray-500">Status:</span>
                    <span
                      className={`ml-2 px-2 py-1 rounded text-xs font-medium ${
                        conversation.status === 'resolved'
                          ? 'bg-green-100 text-green-800'
                          : conversation.status === 'escalated'
                          ? 'bg-red-100 text-red-800'
                          : 'bg-blue-100 text-blue-800'
                      }`}
                    >
                      {conversation.status}
                    </span>
                  </div>
                  <div>
                    <span className="text-gray-500">Priority:</span>
                    <span className="ml-2 font-medium">{conversation.priority}</span>
                  </div>
                  <div>
                    <span className="text-gray-500">Channel:</span>
                    <span className="ml-2 font-medium">{conversation.channel}</span>
                  </div>
                  <div>
                    <span className="text-gray-500">Sentiment:</span>
                    <span className="ml-2 font-medium">
                      {conversation.sentiment_score?.toFixed(2) || 'N/A'}
                    </span>
                  </div>
                </div>
              </div>
            </div>

            {/* Messages */}
            <div className="bg-white rounded-lg shadow">
              <div className="px-6 py-4 border-b border-gray-200">
                <h2 className="text-xl font-semibold text-gray-900">Message History</h2>
              </div>
              <div className="p-6 space-y-4 max-h-[600px] overflow-y-auto">
                {messages.length === 0 ? (
                  <p className="text-center text-gray-500">No messages yet</p>
                ) : (
                  messages.map((message) => (
                    <div
                      key={message.id}
                      className={`flex ${
                        message.sender_type === 'customer' ? 'justify-start' : 'justify-end'
                      }`}
                    >
                      <div
                        className={`max-w-[70%] rounded-lg px-4 py-3 ${
                          message.sender_type === 'customer'
                            ? 'bg-gray-100 text-gray-900'
                            : message.sender_type === 'ai'
                            ? 'bg-blue-100 text-blue-900'
                            : 'bg-green-100 text-green-900'
                        }`}
                      >
                        <div className="flex items-center space-x-2 mb-1">
                          <span className="text-xs font-semibold">
                            {message.sender_type === 'customer'
                              ? 'Customer'
                              : message.sender_type === 'ai'
                              ? 'AI Assistant'
                              : 'Human Agent'}
                          </span>
                          {message.sender_type === 'ai' && message.ai_confidence && (
                            <span className="text-xs text-gray-600">
                              (Confidence: {(message.ai_confidence * 100).toFixed(0)}%)
                            </span>
                          )}
                        </div>
                        <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                        <div className="flex items-center space-x-2 mt-2 text-xs text-gray-600">
                          <span>{new Date(message.timestamp).toLocaleString()}</span>
                          {message.sentiment && (
                            <>
                              <span>•</span>
                              <span>Sentiment: {message.sentiment}</span>
                            </>
                          )}
                        </div>
                      </div>
                    </div>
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

export default ConversationDetail;
