"""
URL configuration for analytics app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AnalyticsMetricViewSet,
    analytics_overview,
    analytics_trends,
    sentiment_analysis,
    top_issues
)

router = DefaultRouter()
router.register(r'metrics', AnalyticsMetricViewSet, basename='analytics-metric')

urlpatterns = [
    path('', include(router.urls)),
    path('overview/', analytics_overview, name='analytics-overview'),
    path('trends/', analytics_trends, name='analytics-trends'),
    path('sentiment/', sentiment_analysis, name='sentiment-analysis'),
    path('top-issues/', top_issues, name='top-issues'),
]
