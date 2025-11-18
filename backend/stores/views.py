"""
Views for store management and knowledge base.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Store, KnowledgeBase
from .serializers import StoreSerializer, KnowledgeBaseSerializer
import csv
import io


class StoreViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Store CRUD operations.
    """
    serializer_class = StoreSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter stores by owner."""
        return Store.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        """Set the owner to the current user."""
        serializer.save(owner=self.request.user)

    @action(detail=True, methods=['get'])
    def api_key(self, request, pk=None):
        """
        Get the API key for a store.
        """
        store = self.get_object()
        return Response({
            'api_key': str(store.api_key),
            'store_name': store.name,
            'domain': store.domain
        })


class KnowledgeBaseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Knowledge Base CRUD operations.
    """
    serializer_class = KnowledgeBaseSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """Filter knowledge base by store owner."""
        store_id = self.request.query_params.get('store', None)
        queryset = KnowledgeBase.objects.filter(
            store__owner=self.request.user
        )

        if store_id:
            queryset = queryset.filter(store_id=store_id)

        return queryset

    @action(detail=False, methods=['post'])
    def bulk_upload(self, request):
        """
        Bulk upload FAQs from CSV file.

        Expected CSV format:
        question,answer,category
        "What is...?","The answer is...","General"
        """
        if 'file' not in request.FILES:
            return Response(
                {'error': 'No file provided'},
                status=status.HTTP_400_BAD_REQUEST
            )

        file = request.FILES['file']
        store_id = request.data.get('store')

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

        # Parse CSV
        try:
            decoded_file = file.read().decode('utf-8')
            csv_reader = csv.DictReader(io.StringIO(decoded_file))

            created_count = 0
            for row in csv_reader:
                KnowledgeBase.objects.create(
                    store=store,
                    question=row['question'],
                    answer=row['answer'],
                    category=row.get('category', 'General')
                )
                created_count += 1

            return Response({
                'message': f'Successfully uploaded {created_count} FAQ entries',
                'count': created_count
            })

        except Exception as e:
            return Response(
                {'error': f'Error processing CSV: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )
