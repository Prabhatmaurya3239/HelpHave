from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.core.paginator import Paginator
from django.db import models
from .models import Transaction
from .forms import TransactionRequestForm
from posts.models import Post

@login_required
def request_item_view(request, post_id):
    post = get_object_or_404(Post, pk=post_id, status='active')
    
    if post.user == request.user:
        messages.error(request, "You cannot request your own item.")
        return redirect('posts:detail', pk=post.pk)
    
    # Check if already requested
    existing_transaction = Transaction.objects.filter(post=post, requester=request.user).first()
    if existing_transaction:
        messages.warning(request, "You have already requested this item.")
        return redirect('posts:detail', pk=post.pk)
    
    if request.method == 'POST':
        form = TransactionRequestForm(request.POST)
        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.post = post
            transaction.requester = request.user
            transaction.owner = post.user
            transaction.save()
            
            messages.success(request, "Request sent successfully!")
            return redirect('posts:detail', pk=post.pk)
    else:
        form = TransactionRequestForm()
    
    return render(request, 'transactions/request.html', {'form': form, 'post': post})

@login_required
def my_transactions_view(request):
    from reviews.models import Review

    status_filter = request.GET.get('status', '')
    transactions = Transaction.objects.filter(
        models.Q(requester=request.user) | models.Q(owner=request.user)
    ).select_related('post', 'post__category', 'requester', 'owner').prefetch_related('post__images').order_by('-created_at')

    if status_filter in dict(Transaction.STATUS_CHOICES):
        transactions = transactions.filter(status=status_filter)

    reviewed_tx_ids = set(
        Review.objects.filter(reviewer=request.user).values_list('transaction_id', flat=True)
    )

    paginator = Paginator(transactions, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'transactions/my_transactions.html', {
        'page_obj': page_obj,
        'status_filter': status_filter,
        'reviewed_tx_ids': reviewed_tx_ids,
    })

@login_required
def accept_transaction_view(request, transaction_id):
    transaction = get_object_or_404(Transaction, pk=transaction_id, owner=request.user)
    
    if transaction.can_be_accepted:
        transaction.status = 'accepted'
        transaction.save()
        messages.success(request, "Transaction accepted!")
    else:
        messages.error(request, "Cannot accept this transaction.")
    
    return redirect('transactions:my_transactions')

@login_required
def complete_transaction_view(request, transaction_id):
    transaction = get_object_or_404(Transaction, pk=transaction_id)
    
    # Both parties can mark as completed
    if request.user in [transaction.requester, transaction.owner] and transaction.can_be_completed:
        transaction.status = 'completed'
        transaction.completed_at = timezone.now()
        transaction.save()
        
        # Update post status if needed
        transaction.post.status = 'completed'
        transaction.post.save()
        
        messages.success(request, "Transaction completed! You can now leave a review.")
    else:
        messages.error(request, "Cannot complete this transaction.")
    
    return redirect('transactions:my_transactions')

@login_required
def cancel_transaction_view(request, transaction_id):
    transaction = get_object_or_404(Transaction, pk=transaction_id)
    
    # Only requester or owner can cancel
    if request.user in [transaction.requester, transaction.owner] and transaction.status in ['pending', 'accepted']:
        transaction.status = 'cancelled'
        transaction.save()
        messages.success(request, "Transaction cancelled.")
    else:
        messages.error(request, "Cannot cancel this transaction.")
    
    return redirect('transactions:my_transactions')
