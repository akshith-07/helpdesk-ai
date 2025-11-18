"""
Models for analytics and performance metrics.
"""
from django.db import models
from stores.models import Store


class AnalyticsMetric(models.Model):
    """
    Daily analytics metrics for store performance tracking.
    """
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='analytics')
    date = models.DateField()
    total_conversations = models.IntegerField(default=0)
    ai_resolved = models.IntegerField(default=0)
    escalated_to_human = models.IntegerField(default=0)
    avg_response_time = models.FloatField(
        default=0.0,
        help_text="Average response time in seconds"
    )
    avg_sentiment = models.FloatField(
        default=0.0,
        help_text="Average sentiment score from -1.0 to 1.0"
    )
    customer_satisfaction = models.FloatField(
        default=0.0,
        help_text="Customer satisfaction score from 1.0 to 5.0"
    )

    class Meta:
        ordering = ['-date']
        unique_together = ['store', 'date']

    def __str__(self):
        return f"{self.store.name} - {self.date}"

    @property
    def ai_resolution_rate(self):
        """Calculate AI resolution rate percentage."""
        if self.total_conversations == 0:
            return 0.0
        return (self.ai_resolved / self.total_conversations) * 100

    @property
    def escalation_rate(self):
        """Calculate escalation rate percentage."""
        if self.total_conversations == 0:
            return 0.0
        return (self.escalated_to_human / self.total_conversations) * 100
