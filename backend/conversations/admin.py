from django.contrib import admin
from .models import Conversation, Message


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'customer_email', 'store', 'status', 'priority', 'sentiment_score', 'created_at']
    list_filter = ['status', 'priority', 'channel', 'created_at']
    search_fields = ['customer_name', 'customer_email', 'conversation_id']
    readonly_fields = ['conversation_id', 'created_at', 'updated_at']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['conversation', 'sender_type', 'content', 'sentiment', 'ai_confidence', 'timestamp']
    list_filter = ['sender_type', 'sentiment', 'timestamp']
    search_fields = ['content', 'conversation__customer_name']
    readonly_fields = ['timestamp']
