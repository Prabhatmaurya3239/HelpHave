from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review
from .forms import ReviewForm
from transactions.models import Transaction

@login_required
def create_review_view(request, transaction_id):
    transaction = get_object_or_404(Transaction, pk=transaction_id, status='completed')
    
    # Determine who to review
    if request.user == transaction.requester:
        reviewed_user = transaction.owner
    elif request.user == transaction.owner:
        reviewed_user = transaction.requester
    else:
        messages.error(request, "You cannot review this transaction.")
        return redirect('transactions:my_transactions')
    
    # Check if already reviewed
    existing_review = Review.objects.filter(transaction=transaction, reviewer=request.user).first()
    if existing_review:
        messages.warning(request, "You have already reviewed this transaction.")
        return redirect('transactions:my_transactions')
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.transaction = transaction
            review.reviewer = request.user
            review.reviewed_user = reviewed_user
            review.save()
            
            messages.success(request, "Review submitted successfully!")
            return redirect('transactions:my_transactions')
    else:
        form = ReviewForm()
    
    return render(request, 'reviews/create.html', {
        'form': form,
        'transaction': transaction,
        'reviewed_user': reviewed_user
    })

@login_required
def user_reviews_view(request, user_id):
    from django.contrib.auth import get_user_model
    from django.db.models import Avg
    User = get_user_model()

    reviewed_user = get_object_or_404(User, pk=user_id)
    reviews = Review.objects.filter(reviewed_user=reviewed_user).select_related(
        'reviewer', 'transaction__post'
    ).order_by('-created_at')

    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    total_reviews = reviews.count()

    breakdown = []
    for star in range(5, 0, -1):
        count = reviews.filter(rating=star).count()
        pct = round((count / total_reviews) * 100) if total_reviews else 0
        breakdown.append({'star': star, 'count': count, 'pct': pct})

    return render(request, 'reviews/user_reviews.html', {
        'reviewed_user': reviewed_user,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1) if avg_rating else 0,
        'total_reviews': total_reviews,
        'breakdown': breakdown,
    })
