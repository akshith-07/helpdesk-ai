# HelpDesk AI - AI Customer Support Copilot

An AI-powered customer support platform that helps e-commerce stores automate customer service using GPT-4. The system provides 24/7 support, sentiment analysis, auto-escalation, and analytics.

## 🚀 Features

- **AI-Powered Chat**: GPT-4 integration for natural language customer support
- **Sentiment Analysis**: Real-time sentiment tracking and analysis
- **Auto-Escalation**: Automatically escalate complex issues to human agents
- **Knowledge Base**: FAQ management with semantic search
- **Analytics Dashboard**: Comprehensive metrics and performance tracking
- **Multi-Tenant**: Support multiple stores from a single platform
- **Embeddable Widget**: Easy-to-integrate chat widget for any website

## 🏗️ Tech Stack

### Backend
- Django 5.0 + Django REST Framework
- MySQL (SQLite for development)
- OpenAI GPT-4 API
- Token-based authentication (dj-rest-auth)

### Frontend
- React 18 with Vite
- Tailwind CSS
- Axios for API calls
- React Router for navigation

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- MySQL (optional, SQLite works for development)
- OpenAI API key

## 🛠️ Setup Instructions

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment file:**
   ```bash
   cp .env.example .env
   ```

5. **Update `.env` with your settings:**
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   OPENAI_API_KEY=sk-your-openai-api-key-here

   # For MySQL (optional)
   DB_ENGINE=django.db.backends.mysql
   DB_NAME=helpdesk_ai
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_HOST=localhost
   DB_PORT=3306
   ```

6. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

7. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run development server:**
   ```bash
   python manage.py runserver
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Create environment file:**
   ```bash
   cp .env.example .env
   ```

4. **Update `.env` if needed:**
   ```env
   VITE_API_BASE_URL=http://localhost:8000/api
   VITE_WS_URL=ws://localhost:8000/ws
   ```

5. **Run development server:**
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## 📚 API Documentation

### Authentication Endpoints

- `POST /api/auth/registration/` - Register new user
- `POST /api/auth/login/` - Login user
- `POST /api/auth/logout/` - Logout user
- `GET /api/auth/user/` - Get current user

### Store Management

- `GET /api/stores/` - List user's stores
- `POST /api/stores/` - Create new store
- `GET /api/stores/{id}/` - Get store details
- `PATCH /api/stores/{id}/` - Update store
- `DELETE /api/stores/{id}/` - Delete store
- `GET /api/stores/{id}/api_key/` - Get store API key

### Knowledge Base

- `GET /api/stores/knowledge/?store={id}` - List FAQs
- `POST /api/stores/knowledge/` - Create FAQ
- `PATCH /api/stores/knowledge/{id}/` - Update FAQ
- `DELETE /api/stores/knowledge/{id}/` - Delete FAQ
- `POST /api/stores/knowledge/bulk-upload/` - Bulk upload CSV

### Conversations

- `GET /api/conversations/` - List conversations
- `GET /api/conversations/{id}/` - Get conversation details
- `POST /api/conversations/{id}/escalate/` - Escalate to human
- `POST /api/conversations/{id}/resolve/` - Mark as resolved

### Customer Chat (Public)

- `POST /api/conversations/start/` - Start new chat
- `POST /api/conversations/message/` - Send message
- `GET /api/conversations/history/{conversation_id}/` - Get history

### Analytics

- `GET /api/analytics/overview/?store={id}` - Dashboard metrics
- `GET /api/analytics/trends/?store={id}` - Time-series data
- `GET /api/analytics/sentiment/?store={id}` - Sentiment analysis
- `GET /api/analytics/top-issues/?store={id}` - Top customer issues

## 🎯 Project Structure

```
helpdesk-ai/
├── backend/
│   ├── helpdesk_backend/     # Main Django project
│   ├── accounts/              # User management
│   ├── stores/                # Store & knowledge base
│   ├── conversations/         # Chat & messages
│   ├── ai_engine/             # OpenAI integration
│   ├── analytics/             # Metrics & analytics
│   └── manage.py
├── frontend/
│   ├── src/
│   │   ├── components/       # React components
│   │   ├── services/         # API services
│   │   ├── context/          # React Context
│   │   ├── pages/            # Page components
│   │   └── App.jsx
│   └── package.json
├── CLAUDE.md                 # Detailed project specification
└── README.md                 # This file
```

## 🚀 Deployment

### Backend (Railway)

1. Create a Railway project
2. Add MySQL database
3. Set environment variables
4. Connect GitHub repository
5. Deploy from main branch

### Frontend (Vercel)

1. Create a Vercel project
2. Connect GitHub repository
3. Set `VITE_API_BASE_URL` environment variable
4. Deploy from main branch

## 🔐 Security Features

- Token-based authentication
- CORS configuration
- Input validation on all endpoints
- SQL injection prevention (Django ORM)
- XSS protection
- Rate limiting (recommended for production)

## 📊 Business Model

- **Free**: 100 conversations/month, 1 store
- **Starter**: $199/month - 1,000 conversations, 3 stores
- **Pro**: $499/month - 5,000 conversations, 10 stores
- **Enterprise**: Custom pricing

## 🎯 Target Market

24 million e-commerce stores globally looking to reduce support costs by 50% while maintaining high customer satisfaction.

## 📝 License

This project is proprietary software. All rights reserved.

## 👥 Contributors

Built with Claude Code by Anthropic

## 📧 Support

For questions or issues, please open a GitHub issue or contact the development team.