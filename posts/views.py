from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Post, PostImage, Category
from .forms import PostForm, PostSearchForm
from django.http import JsonResponse
from django.utils import timezone  
from datetime import datetime

def home_view(request):
    form = PostSearchForm(request.GET)
    posts = Post.objects.filter(status='active').select_related('user', 'category').prefetch_related('images')
    
    if form.is_valid():
        search = form.cleaned_data.get('search')
        category = form.cleaned_data.get('category')
        post_type = form.cleaned_data.get('post_type')
        
        if search:
            posts = posts.filter(
                Q(title__icontains=search) | 
                Q(description__icontains=search)
            )
        
        if category:
            posts = posts.filter(category=category)
            
        if post_type:
            posts = posts.filter(post_type=post_type)
    
    paginator = Paginator(posts, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
        'categories': Category.objects.all()
    }
    return render(request, 'posts/home.html', context)

def post_detail_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/detail.html', {'post': post})


@login_required
def create_post_view(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        category_id = request.POST.get("category")
        post_type = request.POST.get("post_type")
        location = request.POST.get("location", "").strip()
        price = request.POST.get("price")
        expire_at = request.POST.get("expire_at")

        errors = {}

        # Basic validation
        if not title:
            errors["title"] = "Title is required."
        if not description:
            errors["description"] = "Description is required."
        if not category_id:
            errors["category"] = "Category is required."
        if not post_type:
            errors["post_type"] = "Post type is required."
        if not location:
            errors["location"] = "Location is required."

        # Fetch category
        category = None
        if category_id:
            try:
                category = Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                errors["category"] = "Invalid category selected."

        # Convert price
        if price:
            try:
                price = float(price)
            except ValueError:
                errors["price"] = "Price must be a number."

        # Convert expire_at
        if expire_at:
            try:
                expire_at = timezone.datetime.fromisoformat(expire_at)
            except ValueError:
                errors["expire_at"] = "Invalid datetime format."

        if errors:
            return JsonResponse({"success": False, "errors": errors})

        # Create Post
        post = Post.objects.create(
            title=title,
            description=description,
            category=category,
            post_type=post_type,
            user=request.user,
            location=location,
            price=price if price else None,
            expire_at=expire_at if expire_at else None,
        )

        # Handle images
        images = request.FILES.getlist("images")
        for img in images:
            PostImage.objects.create(post=post, image=img)

        return JsonResponse({"success": True, "redirect_url": post.get_absolute_url()})

    else:
        # GET request
        categories = Category.objects.all()
        default_expire = datetime.now().strftime('%Y-%m-%dT00:00')  # today at 12:00 AM
        return render(request, "posts/create.html", {"categories": categories, 'default_expire': default_expire})

@login_required
def my_posts_view(request):
    posts = Post.objects.filter(user=request.user).select_related('category').prefetch_related('images')
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'posts/my_posts.html', {'page_obj': page_obj})

@login_required
def edit_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            
            # Handle new images
            images = request.FILES.getlist('images')
            for image in images:
                PostImage.objects.create(post=post, image=image)
            
            messages.success(request, 'Post updated successfully!')
            return redirect('posts:detail', pk=post.pk)
    else:
        form = PostForm(instance=post)
    
    return render(request, 'posts/edit.html', {'form': form, 'post': post})
