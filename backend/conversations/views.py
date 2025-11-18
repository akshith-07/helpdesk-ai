"""
Views for conversations and messages.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from .models import Conversation, Message
from .serializers import (
    ConversationSerializer,
    ConversationDetailSerializer,
    MessageSerializer
)
from stores.models import Store
from ai_engine.services import AIService
from datetime import datetime


class ConversationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing conversations (dashboard view).
    """
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ConversationDetailSerializer
        return ConversationSerializer

    def get_queryset(self):
        """Filter conversations by store owner."""
        queryset = Conversation.objects.filter(
            store__owner=self.request.user
        )

        # Filter by status
        status_filter = self.request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        # Filter by date range
        start_date = self.request.query_params.get('start_date', None)
        end_date = self.request.query_params.get('end_date', None)

        if start_date:
            queryset = queryset.filter(created_at__gte=start_date)
        if end_date:
            queryset = queryset.filter(created_at__lte=end_date)

        # Filter by sentiment
        sentiment_min = self.request.query_params.get('sentiment_min', None)
        if sentiment_min:
            queryset = queryset.filter(sentiment_score__gte=float(sentiment_min))

        return queryset.order_by('-created_at')

    @action(detail=True, methods=['post'])
    def escalate(self, request, pk=None):
        """
        Escalate conversation to human agent.
        """
        conversation = self.get_object()
        conversation.status = 'escalated'
        conversation.priority = 'high'
        conversation.save()

        # TODO: Send email notification to support team

        return Response({
            'message': 'Conversation escalated successfully',
            'status': conversation.status
        })

    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """
        Mark conversation as resolved.
        """
        conversation = self.get_object()
        conversation.status = 'resolved'
        conversation.save()

        return Response({
            'message': 'Conversation resolved successfully',
            'status': conversation.status
        })


# Customer-facing chat endpoints
@api_view(['POST'])
@permission_classes([AllowAny])
def start_chat(request):
    """
    Start a new chat conversation.

    Required: api_key (store API key)
    Required: customer_name, customer_email
    """
    api_key = request.data.get('api_key') or request.headers.get('X-API-Key')

    if not api_key:
        return Response(
            {'error': 'API key is required'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Verify store API key
    try:
        store = Store.objects.get(api_key=api_key, is_active=True)
    except Store.DoesNotExist:
        return Response(
            {'error': 'Invalid API key'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Create conversation
    customer_name = request.data.get('customer_name', 'Anonymous')
    customer_email = request.data.get('customer_email', '')
    channel = request.data.get('channel', 'chat')

    conversation = Conversation.objects.create(
        store=store,
        customer_name=customer_name,
        customer_email=customer_email,
        channel=channel,
        status='open'
    )

    return Response({
        'conversation_id': str(conversation.conversation_id),
        'message': 'Chat started successfully'
    }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([AllowAny])
def send_message(request):
    """
    Send a message in an existing conversation and get AI response.

    Required: conversation_id, message
    Optional: api_key (for verification)
    """
    conversation_id = request.data.get('conversation_id')
    message_text = request.data.get('message')

    if not conversation_id or not message_text:
        return Response(
            {'error': 'conversation_id and message are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Get conversation
    try:
        conversation = Conversation.objects.get(
            conversation_id=conversation_id
        )
    except Conversation.DoesNotExist:
        return Response(
            {'error': 'Conversation not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    # Save customer message
    customer_message = Message.objects.create(
        conversation=conversation,
        sender_type='customer',
        content=message_text
    )

    # Process with AI
    ai_service = AIService()

    try:
        ai_result = ai_service.process_message(
            message=message_text,
            conversation_id=conversation_id,
            store_id=conversation.store.id
        )

        # Save AI response
        ai_message = Message.objects.create(
            conversation=conversation,
            sender_type='ai',
            content=ai_result['response'],
            sentiment=ai_result['sentiment'],
            ai_confidence=ai_result['confidence']
        )

        # Update customer message sentiment
        customer_message.sentiment = ai_result['sentiment']
        customer_message.save()

        # Check for escalation
        if ai_result['should_escalate']:
            conversation.status = 'escalated'
            conversation.priority = 'high'
            conversation.save()

        response_data = {
            'message_id': ai_message.id,
            'response': ai_result['response'],
            'sentiment': ai_result['sentiment'],
            'escalated': ai_result['should_escalate']
        }

        if ai_result['should_escalate']:
            response_data['escalation_reason'] = ai_result['escalation_reason']

        return Response(response_data)

    except Exception as e:
        return Response(
            {'error': f'Error processing message: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
@permission_classes([AllowAny])
def get_chat_history(request, conversation_id):
    """
    Get chat history for a conversation.
    """
    try:
        conversation = Conversation.objects.get(
            conversation_id=conversation_id
        )
    except Conversation.DoesNotExist:
        return Response(
            {'error': 'Conversation not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    messages = conversation.messages.all()
    serializer = MessageSerializer(messages, many=True)

    return Response({
        'conversation_id': str(conversation.conversation_id),
        'customer_name': conversation.customer_name,
        'status': conversation.status,
        'messages': serializer.data
    })
