from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('post/<int:post_id>/', views.post_chat_view, name='post_chat'),
    path('my-chats/', views.my_chats_view, name='my_chats'),
    path('api/unread-count/', views.get_unread_count, name='unread_count'),
    path('api/notifications/', views.get_notifications, name='notifications'),
    path('api/messages/<int:post_id>/', views.get_new_messages, name='get_new_messages'),
]
