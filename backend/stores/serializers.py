"""
Serializers for stores and knowledge base.
"""
from rest_framework import serializers
from .models import Store, KnowledgeBase


class StoreSerializer(serializers.ModelSerializer):
    """
    Store serializer with owner details.
    """
    owner_email = serializers.EmailField(source='owner.email', read_only=True)

    class Meta:
        model = Store
        fields = [
            'id', 'name', 'domain', 'owner', 'owner_email', 'api_key',
            'subscription_tier', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'api_key', 'created_at', 'updated_at']


class KnowledgeBaseSerializer(serializers.ModelSerializer):
    """
    Knowledge base serializer for FAQ entries.
    """
    class Meta:
        model = KnowledgeBase
        fields = [
            'id', 'store', 'question', 'answer', 'category',
            'is_active', 'usage_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'usage_count', 'created_at', 'updated_at']
