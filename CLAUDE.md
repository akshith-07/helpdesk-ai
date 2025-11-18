# HelpDesk AI - AI Customer Support Copilot for E-commerce

## Project Overview
An AI-powered customer support platform that helps e-commerce stores automate customer service using Google Gemini. The system provides 24/7 support, sentiment analysis, auto-escalation, and analytics.

**Target Market**: 24 million e-commerce stores globally  
**Revenue Model**: $199-999/month per store (SaaS subscription)  
**Value Proposition**: Reduce support costs by 50% while maintaining high customer satisfaction

## Tech Stack
- **Backend**: Django 5.0 + Django REST Framework + MySQL
- **Frontend**: React 18 + Vite + Tailwind CSS (built from scratch, no templates)
- **AI**: Google Gemini 1.5 Flash API for natural language processing
- **Authentication**: dj-rest-auth (token-based authentication)
- **Real-time**: WebSockets for live chat
- **Deployment**: Railway (backend), Vercel (frontend)

## Project Structure
helpdesk-ai/
├── backend/ # Django project
│ ├── helpdesk_backend/ # Main Django project
│ │ ├── settings.py
│ │ ├── urls.py
│ │ └── wsgi.py
│ ├── accounts/ # User management app
│ │ ├── models.py
│ │ ├── views.py
│ │ ├── serializers.py
│ │ └── urls.py
│ ├── stores/ # E-commerce store profiles app
│ │ ├── models.py # Store, KnowledgeBase models
│ │ ├── views.py
│ │ ├── serializers.py
│ │ └── urls.py
│ ├── conversations/ # Chat history & tickets app
│ │ ├── models.py # Conversation, Message models
│ │ ├── views.py
│ │ ├── serializers.py
│ │ └── urls.py
│ ├── ai_engine/ # AI processing & responses app
│ │ ├── services.py # AIService class
│ │ ├── utils.py
│ │ └── prompts.py
│ ├── analytics/ # Performance metrics app
│ │ ├── models.py # AnalyticsMetric model
│ │ ├── views.py
│ │ └── serializers.py
│ ├── requirements.txt
│ └── manage.py
│
├── frontend/ # React project
│ ├── src/
│ │ ├── components/ # React components
│ │ │ ├── auth/
│ │ │ │ ├── LoginForm.jsx
│ │ │ │ └── RegisterForm.jsx
│ │ │ ├── dashboard/
│ │ │ │ ├── DashboardOverview.jsx
│ │ │ │ ├── ConversationList.jsx
│ │ │ │ ├── ConversationDetail.jsx
│ │ │ │ └── MetricsCard.jsx
│ │ │ ├── knowledge/
│ │ │ │ ├── KnowledgeBaseManager.jsx
│ │ │ │ └── FAQForm.jsx
│ │ │ ├── chat/
│ │ │ │ ├── ChatWidget.jsx
│ │ │ │ ├── ChatWindow.jsx
│ │ │ │ └── MessageBubble.jsx
│ │ │ └── common/
│ │ │ ├── Navbar.jsx
│ │ │ ├── Sidebar.jsx
│ │ │ └── LoadingSpinner.jsx
│ │ ├── services/ # API services
│ │ │ ├── api.js
│ │ │ ├── authService.js
│ │ │ ├── storeService.js
│ │ │ └── conversationService.js
│ │ ├── context/ # React Context
│ │ │ ├── AuthContext.jsx
│ │ │ └── StoreContext.jsx
│ │ ├── pages/ # Page components
│ │ │ ├── Login.jsx
│ │ │ ├── Dashboard.jsx
│ │ │ ├── Conversations.jsx
│ │ │ └── Analytics.jsx
│ │ ├── App.jsx
│ │ └── main.jsx
│ ├── package.json
│ └── vite.config.js
│
├── CLAUDE.md # This file
└── README.md

text

## Database Models

### Store Model
- `name` - Store name (CharField, max_length=200)
- `domain` - Store website URL (URLField, unique=True)
- `owner` - Store owner (ForeignKey to User)
- `api_key` - Unique API key for widget (UUIDField, auto-generated)
- `subscription_tier` - Subscription level (choices: free/starter/pro/enterprise)
- `is_active` - Active status (BooleanField, default=True)
- `created_at`, `updated_at` - Timestamps

### Conversation Model
- `store` - Related store (ForeignKey to Store)
- `customer_name` - Customer name (CharField, max_length=200)
- `customer_email` - Customer email (EmailField)
- `conversation_id` - Unique conversation ID (UUIDField)
- `channel` - Communication channel (choices: chat/email/social)
- `status` - Current status (choices: open/in_progress/resolved/escalated)
- `priority` - Priority level (choices: low/medium/high/urgent)
- `sentiment_score` - Overall sentiment (-1.0 to 1.0, FloatField)
- `created_at`, `updated_at` - Timestamps

### Message Model
- `conversation` - Related conversation (ForeignKey to Conversation)
- `sender_type` - Who sent message (choices: customer/ai/human_agent)
- `content` - Message text (TextField)
- `sentiment` - Message sentiment (CharField: positive/neutral/negative)
- `ai_confidence` - AI confidence score (FloatField, 0.0-1.0)
- `timestamp` - When sent (DateTimeField, auto_now_add=True)

### KnowledgeBase Model
- `store` - Related store (ForeignKey to Store)
- `question` - FAQ question (TextField)
- `answer` - FAQ answer (TextField)
- `category` - Topic category (CharField, max_length=100)
- `is_active` - Active status (BooleanField, default=True)
- `usage_count` - Times used by AI (IntegerField, default=0)
- `created_at`, `updated_at` - Timestamps

### AnalyticsMetric Model
- `store` - Related store (ForeignKey to Store)
- `date` - Metric date (DateField)
- `total_conversations` - Total chats (IntegerField)
- `ai_resolved` - AI-resolved count (IntegerField)
- `escalated_to_human` - Human escalation count (IntegerField)
- `avg_response_time` - Average response seconds (FloatField)
- `avg_sentiment` - Average sentiment score (FloatField)
- `customer_satisfaction` - CSAT score 1-5 (FloatField)

## Core Features

### 1. AI Chat Engine
- Real-time customer conversations via WebSocket
- GPT-4 integration for natural language understanding
- Context-aware responses using conversation history
- Knowledge base search for relevant FAQs
- Multi-turn conversation handling

### 2. Sentiment Analysis
- Analyze sentiment on every incoming message
- Score from -1 (very negative) to +1 (very positive)
- Track sentiment trends over time
- Alert on negative sentiment spikes

### 3. Auto-Escalation
- Automatically route to human agent when:
  - AI confidence score < 0.7
  - Customer sentiment is very negative (< -0.6)
  - Customer explicitly requests human agent
  - Conversation unresolved after N turns
- Email/SMS notification to support team

### 4. Knowledge Base Management
- CRUD interface for FAQs
- Category organization
- CSV bulk upload
- Usage analytics per FAQ
- Semantic search integration

### 5. Analytics Dashboard
- Key metrics: resolution rate, response time, sentiment
- Time-series charts for trends
- Sentiment distribution pie chart
- Top issues bar chart
- Export to CSV

### 6. Embeddable Chat Widget
- Lightweight JavaScript snippet
- Floating chat button (customizable position)
- Expandable chat window
- Typing indicator
- Message history persistence
- Mobile responsive

### 7. Multi-Tenant Architecture
- Single platform supporting unlimited stores
- Data isolation per store
- API key authentication for widgets
- Per-store analytics and settings

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Store owner registration
- `POST /api/auth/login/` - Login (returns token)
- `POST /api/auth/logout/` - Logout
- `GET /api/auth/user/` - Current user details

### Store Management
- `GET /api/stores/` - List user's stores
- `POST /api/stores/` - Create new store
- `GET /api/stores/{id}/` - Store details
- `PATCH /api/stores/{id}/` - Update store
- `DELETE /api/stores/{id}/` - Delete store
- `GET /api/stores/{id}/api-key/` - Get API key for widget

### Knowledge Base
- `GET /api/stores/{store_id}/knowledge/` - List FAQs
- `POST /api/stores/{store_id}/knowledge/` - Add FAQ
- `PATCH /api/knowledge/{id}/` - Update FAQ
- `DELETE /api/knowledge/{id}/` - Delete FAQ
- `POST /api/knowledge/bulk-upload/` - CSV bulk upload

### Conversations (Customer-facing)
- `POST /api/chat/start/` - Start new conversation (requires store API key)
- `POST /api/chat/message/` - Send message to AI
- `GET /api/chat/history/{conversation_id}/` - Get chat history

### Conversations (Dashboard)
- `GET /api/conversations/` - List conversations (with filters: status, date, sentiment)
- `GET /api/conversations/{id}/` - Conversation details with full message history
- `PATCH /api/conversations/{id}/` - Update status/priority
- `POST /api/conversations/{id}/escalate/` - Escalate to human agent
- `POST /api/conversations/{id}/resolve/` - Mark as resolved

### Analytics
- `GET /api/analytics/overview/` - Dashboard summary metrics
- `GET /api/analytics/trends/?start_date=&end_date=` - Time-series data
- `GET /api/analytics/sentiment-analysis/` - Sentiment distribution
- `GET /api/analytics/top-issues/` - Most common customer questions

## Environment Variables

### Backend (.env)
SECRET_KEY=your-django-secret-key-here
DEBUG=True
DATABASE_URL=mysql://username:password@localhost:3306/helpdesk_ai
GEMINI_API_KEY=your-gemini-api-key-here
CORS_ALLOWED_ORIGINS=http://localhost:3000,https://yourdomain.com
REDIS_URL=redis://localhost:6379/0
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

text

### Frontend (.env)
VITE_API_BASE_URL=http://localhost:8000/api
VITE_WIDGET_URL=http://localhost:3000/widget.js
VITE_WS_URL=ws://localhost:8000/ws

text

## Development Workflow

### Backend Setup
cd backend
python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver # Runs on port 8000

text

### Frontend Setup
cd frontend
npm install
npm run dev # Runs on port 3000

text

### Running Both
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- Admin: `http://localhost:8000/admin`

## Coding Conventions

### Python (Backend)
- Follow PEP 8 style guide
- Use `snake_case` for variables and functions
- Use `CamelCase` for class names
- Docstrings for all functions and classes
- Type hints where applicable
- Keep functions under 50 lines
- Use meaningful variable names

### JavaScript (Frontend)
- Use ES6+ syntax (const/let, arrow functions, destructuring)
- Use `camelCase` for variables and functions
- Use `PascalCase` for React components
- Functional components with hooks (no class components)
- Props destructuring in component parameters
- Keep components under 200 lines (split if larger)
- Use meaningful component and variable names

### API Communication
- Use Axios for all HTTP requests
- Centralized API configuration in `services/api.js`
- Handle errors with try-catch blocks
- Display user-friendly error messages
- Include loading states for async operations

### UI/UX Standards
- Mobile-first responsive design
- Tailwind CSS utility classes
- Consistent color scheme (primary, secondary, success, warning, danger)
- Loading spinners for async actions
- Toast notifications for success/error messages
- Form validation with clear error messages
- Accessible (ARIA labels, keyboard navigation)

## Business Model

### Pricing Tiers
- **Free**: 100 conversations/month, 1 store, basic analytics
- **Starter**: $199/month - 1,000 conversations, 3 stores, email support
- **Pro**: $499/month - 5,000 conversations, 10 stores, priority support, custom branding
- **Enterprise**: Custom pricing - Unlimited conversations/stores, dedicated support, SLA

### Target Customers
1. **Primary**: Small-to-medium e-commerce stores (Shopify, WooCommerce, custom)
2. **Secondary**: SaaS companies with customer support needs
3. **Tertiary**: Service businesses with online booking/inquiries

### Success Metrics
- 50% reduction in support costs for customers
- <5 second average AI response time
- 70%+ AI resolution rate (no human escalation needed)
- 4.5+ customer satisfaction score (CSAT)
- 30-day customer retention rate >90%

## AI Engine Implementation

### AIService Class Methods

**`process_message(message, conversation_id, store_id)`**
1. Retrieve conversation history from database
2. Fetch relevant knowledge base entries using keyword matching
3. Build context prompt for Gemini:
   - System role: "You are a helpful customer support agent for [Store Name]"
   - Conversation history (last 10 messages)
   - Relevant FAQs from knowledge base
   - Current customer message
4. Call Google Gemini API (gemini-1.5-flash model)
5. Analyze sentiment of customer message
6. Calculate AI confidence score based on response
7. Save Message to database (sender_type='ai')
8. Return AI response to customer

**`analyze_sentiment(text)`**
- Use Gemini or simple keyword matching
- Classify as: positive/neutral/negative
- Return sentiment score (-1.0 to 1.0)

**`should_escalate(conversation_id)`**
- Check if AI confidence < 0.7
- Check if customer sentiment < -0.6 (very negative)
- Check if customer message contains keywords: "speak to human", "manager", "representative"
- Check if conversation has >10 turns without resolution
- Return True/False with escalation reason

**`search_knowledge_base(query, store_id)`**
- Use keyword matching or embeddings (if time permits)
- Return top 3 most relevant FAQs
- Increment usage_count for returned FAQs

## Security & Best Practices

1. **Input Validation**: Validate all user inputs on backend
2. **SQL Injection Prevention**: Use Django ORM (never raw SQL)
3. **XSS Protection**: Sanitize all user-generated content
4. **CORS**: Properly configure allowed origins
5. **Rate Limiting**: Limit API requests per IP/user
6. **API Key Security**: Store hashed, rotate regularly
7. **Environment Variables**: Never commit secrets to git
8. **HTTPS**: Use in production (configure reverse proxy)
9. **Password Hashing**: Django default (PBKDF2)
10. **Token Expiration**: Implement token refresh mechanism

## Testing Strategy

### Backend Tests
- Unit tests for models, serializers, views
- Integration tests for API endpoints
- Test AI service with mock Gemini responses
- Test auto-escalation logic

### Frontend Tests
- Component tests with React Testing Library
- Integration tests for user flows
- E2E tests with Cypress (if time permits)

### Manual Testing Checklist
- [ ] User registration and login
- [ ] Store creation and API key generation
- [ ] Knowledge base CRUD operations
- [ ] Chat widget integration on test website
- [ ] AI responses with knowledge base context
- [ ] Sentiment analysis accuracy
- [ ] Auto-escalation triggers
- [ ] Dashboard metrics display
- [ ] Mobile responsiveness

## Deployment

### Backend (Railway)
1. Create Railway project
2. Add MySQL database
3. Set environment variables
4. Connect GitHub repo
5. Deploy (automatic from main branch)

### Frontend (Vercel)
1. Create Vercel project
2. Connect GitHub repo
3. Set environment variables (VITE_API_BASE_URL)
4. Deploy (automatic from main branch)

### Domain Setup
- Backend: api.helpdesk-ai.com
- Frontend: app.helpdesk-ai.com
- Widget: widget.helpdesk-ai.com

## Next Steps (Build Order)

1. ✅ Create CLAUDE.md (this file)
2. ⬜ Set up Django project structure with apps
3. ⬜ Create database models and migrations
4. ⬜ Build REST API endpoints with DRF
5. ⬜ Implement dj-rest-auth authentication
6. ⬜ Create AI engine service with OpenAI integration
7. ⬜ Set up React project with Vite
8. ⬜ Build authentication pages (login/register)
9. ⬜ Create dashboard UI with metrics
10. ⬜ Build conversation list and detail views
11. ⬜ Implement knowledge base manager
12. ⬜ Create embeddable chat widget
13. ⬜ Add analytics dashboard with charts
14. ⬜ Test end-to-end flows
15. ⬜ Deploy to production
16. ⬜ Create demo for Pipes N Tiles

## Important Notes

- Build everything from scratch (no templates except basic Vite React setup)
- Use MySQL for database (client preference)
- Focus on e-commerce use cases first
- Make widget integration trivial (<5 minutes for stores)
- Ensure mobile responsive design throughout
- Prioritize AI response quality over speed
- Keep UI clean and professional
- Document all API endpoints thoroughly

## First Customer: Pipes N Tiles

After completing the MVP, deploy a branded version for Pipes N Tiles (plumbing supplies e-commerce store) with:
- Custom knowledge base about plumbing products
- Product-specific FAQs
- Integration with their existing website
- Training on common customer inquiries
- Success metrics tracking

This will serve as case study for selling to other e-commerce stores.
