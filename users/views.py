from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .forms import SignUpForm, ProfileUpdateForm
import random
from django.shortcuts import render, get_object_or_404
from .models import User
from posts.models import Post
from transactions.models import Transaction
from reviews.models import Review
from django.db.models import Avg
from django.db.models import Q

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Simulate OTP verification (print to console for demo)
            otp = random.randint(100000, 999999)
            print(f"OTP for {user.username}: {otp}")
            messages.success(request, f'Account created! OTP sent to console: {otp}')
            
            # Auto-login for demo purposes
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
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

    # Recent posts
    recent_posts = Post.objects.filter(user=profile_user).order_by('-created_at')[:5]

    # Transactions count (owner or requester)
    transactions_count = Transaction.objects.filter(
        Q(owner=profile_user) | Q(requester=profile_user)
    ).count()

    # Reviews and rating
    reviews = Review.objects.filter(reviewed_user=profile_user).order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    context = {
        'profile_user': profile_user,
        'recent_posts': recent_posts,
        'reviews': reviews,
        'posts_count': recent_posts.count(),
        'transactions_count': transactions_count,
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
