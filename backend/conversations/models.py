"""
Models for customer conversations and messages.
"""
import uuid
from django.db import models
from stores.models import Store


class Conversation(models.Model):
    """
    Customer conversation/ticket model.
    """
    CHANNEL_CHOICES = [
        ('chat', 'Chat'),
        ('email', 'Email'),
        ('social', 'Social Media'),
    ]

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('escalated', 'Escalated'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]

    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='conversations')
    customer_name = models.CharField(max_length=200)
    customer_email = models.EmailField()
    conversation_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    channel = models.CharField(max_length=20, choices=CHANNEL_CHOICES, default='chat')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    sentiment_score = models.FloatField(default=0.0, help_text="Overall sentiment from -1.0 to 1.0")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.customer_name} - {self.conversation_id}"


class Message(models.Model):
    """
    Individual messages within a conversation.
    """
    SENDER_TYPE_CHOICES = [
        ('customer', 'Customer'),
        ('ai', 'AI Agent'),
        ('human_agent', 'Human Agent'),
    ]

    SENTIMENT_CHOICES = [
        ('positive', 'Positive'),
        ('neutral', 'Neutral'),
        ('negative', 'Negative'),
    ]

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender_type = models.CharField(max_length=20, choices=SENDER_TYPE_CHOICES)
    content = models.TextField()
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, default='neutral')
    ai_confidence = models.FloatField(
        default=1.0,
        help_text="AI confidence score from 0.0 to 1.0"
    )
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.sender_type} - {self.content[:50]}"
