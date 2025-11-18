from django.contrib import admin
from .models import AnalyticsMetric


@admin.register(AnalyticsMetric)
class AnalyticsMetricAdmin(admin.ModelAdmin):
    list_display = ['store', 'date', 'total_conversations', 'ai_resolved', 'escalated_to_human', 'avg_sentiment', 'customer_satisfaction']
    list_filter = ['store', 'date']
    search_fields = ['store__name']
    readonly_fields = ['ai_resolution_rate', 'escalation_rate']
