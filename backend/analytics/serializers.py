"""
Serializers for analytics metrics.
"""
from rest_framework import serializers
from .models import AnalyticsMetric


class AnalyticsMetricSerializer(serializers.ModelSerializer):
    """
    Analytics metric serializer with calculated rates.
    """
    ai_resolution_rate = serializers.FloatField(read_only=True)
    escalation_rate = serializers.FloatField(read_only=True)
    store_name = serializers.CharField(source='store.name', read_only=True)

    class Meta:
        model = AnalyticsMetric
        fields = [
            'id', 'store', 'store_name', 'date', 'total_conversations',
            'ai_resolved', 'escalated_to_human', 'avg_response_time',
            'avg_sentiment', 'customer_satisfaction', 'ai_resolution_rate',
            'escalation_rate'
        ]
        read_only_fields = ['id']
