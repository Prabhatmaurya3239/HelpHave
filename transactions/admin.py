from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('post', 'requester', 'owner', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('post__title', 'requester__username', 'owner__username')
