"""
Views for analytics and metrics.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Avg, Count, Sum
from datetime import datetime, timedelta
from .models import AnalyticsMetric
from .serializers import AnalyticsMetricSerializer
from conversations.models import Conversation, Message
from stores.models import Store


class AnalyticsMetricViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing analytics metrics.
    """
    serializer_class = AnalyticsMetricSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter analytics by store owner."""
        store_id = self.request.query_params.get('store', None)
        queryset = AnalyticsMetric.objects.filter(
            store__owner=self.request.user
        )

        if store_id:
            queryset = queryset.filter(store_id=store_id)

        # Filter by date range
        start_date = self.request.query_params.get('start_date', None)
        end_date = self.request.query_params.get('end_date', None)

        if start_date:
            queryset = queryset.filter(date__gte=start_date)
        if end_date:
            queryset = queryset.filter(date__lte=end_date)

        return queryset.order_by('-date')


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def analytics_overview(request):
    """
    Get dashboard overview metrics.
    """
    store_id = request.query_params.get('store', None)

    if not store_id:
        return Response(
            {'error': 'Store ID is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Verify store ownership
    try:
        store = Store.objects.get(id=store_id, owner=request.user)
    except Store.DoesNotExist:
        return Response(
            {'error': 'Store not found or access denied'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Get date range (last 30 days by default)
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=30)

    # Get conversations in date range
    conversations = Conversation.objects.filter(
        store=store,
        created_at__date__gte=start_date,
        created_at__date__lte=end_date
    )

    total_conversations = conversations.count()
    resolved = conversations.filter(status='resolved').count()
    escalated = conversations.filter(status='escalated').count()

    # Calculate AI resolution rate
    ai_resolved = resolved - escalated if resolved > escalated else 0
    ai_resolution_rate = (ai_resolved / total_conversations * 100) if total_conversations > 0 else 0

    # Get average sentiment
    avg_sentiment = conversations.aggregate(
        avg_sentiment=Avg('sentiment_score')
    )['avg_sentiment'] or 0.0

    # Get average response time (placeholder - would need timestamps)
    avg_response_time = 5.2  # seconds

    # Get message stats
    total_messages = Message.objects.filter(
        conversation__store=store,
        timestamp__date__gte=start_date
    ).count()

    return Response({
        'total_conversations': total_conversations,
        'ai_resolved': ai_resolved,
        'escalated_to_human': escalated,
        'ai_resolution_rate': round(ai_resolution_rate, 2),
        'avg_sentiment': round(avg_sentiment, 2),
        'avg_response_time': avg_response_time,
        'total_messages': total_messages,
        'date_range': {
            'start': start_date,
            'end': end_date
        }
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def analytics_trends(request):
    """
    Get time-series analytics data.
    """
    store_id = request.query_params.get('store', None)

    if not store_id:
        return Response(
            {'error': 'Store ID is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Verify store ownership
    try:
        store = Store.objects.get(id=store_id, owner=request.user)
    except Store.DoesNotExist:
        return Response(
            {'error': 'Store not found or access denied'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Get date range
    start_date_str = request.query_params.get('start_date')
    end_date_str = request.query_params.get('end_date')

    if start_date_str:
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
    else:
        start_date = datetime.now().date() - timedelta(days=30)

    if end_date_str:
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
    else:
        end_date = datetime.now().date()

    # Get analytics metrics
    metrics = AnalyticsMetric.objects.filter(
        store=store,
        date__gte=start_date,
        date__lte=end_date
    ).order_by('date')

    serializer = AnalyticsMetricSerializer(metrics, many=True)

    return Response({
        'trends': serializer.data,
        'date_range': {
            'start': start_date,
            'end': end_date
        }
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def sentiment_analysis(request):
    """
    Get sentiment distribution analysis.
    """
    store_id = request.query_params.get('store', None)

    if not store_id:
        return Response(
            {'error': 'Store ID is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Verify store ownership
    try:
        store = Store.objects.get(id=store_id, owner=request.user)
    except Store.DoesNotExist:
        return Response(
            {'error': 'Store not found or access denied'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Get sentiment distribution
    messages = Message.objects.filter(
        conversation__store=store,
        sender_type='customer'
    )

    sentiment_counts = messages.values('sentiment').annotate(
        count=Count('id')
    )

    # Format response
    sentiment_data = {
        'positive': 0,
        'neutral': 0,
        'negative': 0
    }

    for item in sentiment_counts:
        sentiment_data[item['sentiment']] = item['count']

    total = sum(sentiment_data.values())

    return Response({
        'sentiment_distribution': sentiment_data,
        'total_messages': total,
        'percentages': {
            'positive': round(sentiment_data['positive'] / total * 100, 2) if total > 0 else 0,
            'neutral': round(sentiment_data['neutral'] / total * 100, 2) if total > 0 else 0,
            'negative': round(sentiment_data['negative'] / total * 100, 2) if total > 0 else 0,
        }
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def top_issues(request):
    """
    Get top customer issues/questions.
    """
    store_id = request.query_params.get('store', None)

    if not store_id:
        return Response(
            {'error': 'Store ID is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Verify store ownership
    try:
        store = Store.objects.get(id=store_id, owner=request.user)
    except Store.DoesNotExist:
        return Response(
            {'error': 'Store not found or access denied'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Get most common keywords from customer messages
    # This is a simplified implementation - in production, use NLP/clustering
    conversations = Conversation.objects.filter(
        store=store
    ).order_by('-created_at')[:100]

    # Group by priority and status
    issue_data = conversations.values('status', 'priority').annotate(
        count=Count('id')
    ).order_by('-count')

    return Response({
        'top_issues': list(issue_data),
        'total_analyzed': conversations.count()
    })
