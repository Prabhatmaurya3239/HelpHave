from django.urls import path
from . import views

app_name = 'transactions'

urlpatterns = [
    path('request/<int:post_id>/', views.request_item_view, name='request'),
    path('my-transactions/', views.my_transactions_view, name='my_transactions'),
    path('accept/<int:transaction_id>/', views.accept_transaction_view, name='accept'),
    path('complete/<int:transaction_id>/', views.complete_transaction_view, name='complete'),
    path('cancel/<int:transaction_id>/', views.cancel_transaction_view, name='cancel'),
]
