from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('create/<int:transaction_id>/', views.create_review_view, name='create'),
    path('user/<int:user_id>/', views.user_reviews_view, name='user_reviews'),
]
