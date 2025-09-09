from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg, Q
from posts.models import Post
from transactions.models import Transaction
from reviews.models import Review

@login_required
def dashboard_view(request):
    user = request.user
    
    # User's posts statistics
    total_posts = Post.objects.filter(user=user).count()
    active_posts = Post.objects.filter(user=user, status='active').count()
    
    # Transaction statistics
    total_transactions = Transaction.objects.filter(
        Q(requester=user) | Q(owner=user)
    ).count()
    
    completed_transactions = Transaction.objects.filter(
        Q(requester=user) | Q(owner=user),
        status='completed'
    ).count()
    
    pending_requests = Transaction.objects.filter(
        owner=user, status='pending'
    ).count()
    
    # CO₂ savings calculation (2kg per completed transaction)
    co2_saved = completed_transactions * 2
    
    # User rating
    user_reviews = Review.objects.filter(reviewed_user=user)
    user_rating = user_reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    total_reviews = user_reviews.count()
    
    # Recent activity
    recent_transactions = Transaction.objects.filter(
        Q(requester=user) | Q(owner=user)
    ).select_related('post', 'requester', 'owner').order_by('-created_at')[:5]
    
    context = {
        'total_posts': total_posts,
        'active_posts': active_posts,
        'total_transactions': total_transactions,
        'completed_transactions': completed_transactions,
        'pending_requests': pending_requests,
        'co2_saved': co2_saved,
        'user_rating': round(user_rating, 1) if user_rating else 0,
        'total_reviews': total_reviews,
        'recent_transactions': recent_transactions,
    }
    
    return render(request, 'dashboard/dashboard.html', context)
