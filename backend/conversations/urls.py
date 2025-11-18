"""
URL configuration for conversations app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ConversationViewSet,
    start_chat,
    send_message,
    get_chat_history
)

router = DefaultRouter()
router.register(r'', ConversationViewSet, basename='conversation')

urlpatterns = [
    # Dashboard endpoints (authenticated)
    path('', include(router.urls)),

    # Customer-facing chat endpoints (public)
    path('start/', start_chat, name='start-chat'),
    path('message/', send_message, name='send-message'),
    path('history/<str:conversation_id>/', get_chat_history, name='chat-history'),
]
