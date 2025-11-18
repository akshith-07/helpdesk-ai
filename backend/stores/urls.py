"""
URL configuration for stores app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StoreViewSet, KnowledgeBaseViewSet

router = DefaultRouter()
router.register(r'', StoreViewSet, basename='store')
router.register(r'(?P<store_id>[^/.]+)/knowledge', KnowledgeBaseViewSet, basename='knowledge')

urlpatterns = [
    path('', include(router.urls)),
    path('knowledge/', KnowledgeBaseViewSet.as_view({'get': 'list', 'post': 'create'}), name='knowledge-list'),
    path('knowledge/<int:pk>/', KnowledgeBaseViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='knowledge-detail'),
    path('knowledge/bulk-upload/', KnowledgeBaseViewSet.as_view({'post': 'bulk_upload'}), name='knowledge-bulk-upload'),
]
