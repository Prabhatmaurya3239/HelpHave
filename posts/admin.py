from django.contrib import admin
from .models import Category, Post, PostImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name',)

class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'post_type', 'category', 'user', 'status', 'created_at')
    list_filter = ('post_type', 'status', 'category', 'created_at')
    search_fields = ('title', 'description', 'user__username')
    inlines = [PostImageInline]
