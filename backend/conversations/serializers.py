"""
Serializers for conversations and messages.
"""
from rest_framework import serializers
from .models import Conversation, Message


class MessageSerializer(serializers.ModelSerializer):
    """
    Message serializer with full details.
    """
    class Meta:
        model = Message
        fields = [
            'id', 'conversation', 'sender_type', 'content',
            'sentiment', 'ai_confidence', 'timestamp'
        ]
        read_only_fields = ['id', 'timestamp']


class ConversationSerializer(serializers.ModelSerializer):
    """
    Conversation serializer with message count.
    """
    message_count = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = [
            'id', 'store', 'customer_name', 'customer_email',
            'conversation_id', 'channel', 'status', 'priority',
            'sentiment_score', 'message_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'conversation_id', 'created_at', 'updated_at']

    def get_message_count(self, obj):
        """Get the number of messages in conversation."""
        return obj.messages.count()


class ConversationDetailSerializer(serializers.ModelSerializer):
    """
    Detailed conversation serializer with all messages.
    """
    messages = MessageSerializer(many=True, read_only=True)
    store_name = serializers.CharField(source='store.name', read_only=True)

    class Meta:
        model = Conversation
        fields = [
            'id', 'store', 'store_name', 'customer_name', 'customer_email',
            'conversation_id', 'channel', 'status', 'priority',
            'sentiment_score', 'messages', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'conversation_id', 'created_at', 'updated_at']
