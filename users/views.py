from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg, Q
from .forms import SignUpForm, ProfileUpdateForm
from .models import User
from posts.models import Post
from transactions.models import Transaction
from reviews.models import Review


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('posts:home')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to HelpHave, {user.full_name}! Your account has been created.')
            return redirect('posts:home')
    else:
        form = SignUpForm()

    return render(request, 'users/signup.html', {'form': form})


@login_required
def profile_view(request, user_id=None):
    if user_id:
        profile_user = get_object_or_404(User, id=user_id)
    else:
        profile_user = request.user

    all_posts = Post.objects.filter(user=profile_user).select_related('category').order_by('-created_at')
    recent_posts = all_posts[:6]
    posts_count = all_posts.count()

    transactions_count = Transaction.objects.filter(
        Q(owner=profile_user) | Q(requester=profile_user)
    ).count()
    completed_count = Transaction.objects.filter(
        Q(owner=profile_user) | Q(requester=profile_user),
        status='completed'
    ).count()

    reviews = Review.objects.filter(reviewed_user=profile_user).select_related(
        'reviewer', 'transaction__post'
    ).order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    context = {
        'profile_user': profile_user,
        'recent_posts': recent_posts,
        'reviews': reviews,
        'posts_count': posts_count,
        'transactions_count': transactions_count,
        'completed_count': completed_count,
        'co2_saved': completed_count * 2,
        'avg_rating': avg_rating,
    }
    return render(request, 'users/profile.html', context)


@login_required
def profile_edit_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:profile')
    else:
        form = ProfileUpdateForm(instance=request.user)
    
    return render(request, 'users/profile_edit.html', {'form': form})
