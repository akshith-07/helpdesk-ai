"""
Models for store management and knowledge base.
"""
import uuid
from django.db import models
from django.contrib.auth.models import User


class Store(models.Model):
    """
    E-commerce store model for multi-tenant architecture.
    """
    SUBSCRIPTION_CHOICES = [
        ('free', 'Free'),
        ('starter', 'Starter'),
        ('pro', 'Pro'),
        ('enterprise', 'Enterprise'),
    ]

    name = models.CharField(max_length=200)
    domain = models.URLField(unique=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='stores')
    api_key = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    subscription_tier = models.CharField(
        max_length=20,
        choices=SUBSCRIPTION_CHOICES,
        default='free'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class KnowledgeBase(models.Model):
    """
    FAQ and knowledge base entries for AI context.
    """
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='knowledge_base')
    question = models.TextField()
    answer = models.TextField()
    category = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    usage_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-usage_count', '-created_at']
        verbose_name_plural = 'Knowledge Base Entries'

    def __str__(self):
        return f"{self.store.name} - {self.question[:50]}"
