from django.contrib import admin
from .models import Store, KnowledgeBase


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ['name', 'domain', 'owner', 'subscription_tier', 'is_active', 'created_at']
    list_filter = ['subscription_tier', 'is_active', 'created_at']
    search_fields = ['name', 'domain', 'owner__username', 'owner__email']
    readonly_fields = ['api_key', 'created_at', 'updated_at']


@admin.register(KnowledgeBase)
class KnowledgeBaseAdmin(admin.ModelAdmin):
    list_display = ['store', 'question', 'category', 'is_active', 'usage_count', 'created_at']
    list_filter = ['store', 'category', 'is_active', 'created_at']
    search_fields = ['question', 'answer', 'category']
    readonly_fields = ['usage_count', 'created_at', 'updated_at']
