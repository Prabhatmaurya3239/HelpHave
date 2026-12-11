from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('post/<int:pk>/', views.post_detail_view, name='detail'),
    path('create/', views.create_post_view, name='create'),
    path('my-posts/', views.my_posts_view, name='my_posts'),
    path('post/<int:pk>/edit/', views.edit_post_view, name='edit'),
    path('post/<int:pk>/delete/', views.delete_post_view, name='delete'),
    path('remove-image/<int:image_id>/', views.remove_post_image_view, name='remove_image'),
]
