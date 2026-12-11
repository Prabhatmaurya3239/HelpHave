from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Post, PostImage, Category
from .forms import PostForm, PostEditForm, PostSearchForm
from transactions.models import Transaction


def home_view(request):
    form = PostSearchForm(request.GET)
    posts = Post.objects.filter(status='active').select_related('user', 'category').prefetch_related('images')

    selected_category = request.GET.get('category', '')
    selected_type = request.GET.get('post_type', '')
    search_query = request.GET.get('search', '').strip()

    if form.is_valid():
        search = form.cleaned_data.get('search')
        category = form.cleaned_data.get('category')
        post_type = form.cleaned_data.get('post_type')

        if search:
            posts = posts.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(location__icontains=search)
            )

        if category:
            posts = posts.filter(category=category)

        if post_type:
            posts = posts.filter(post_type=post_type)

    paginator = Paginator(posts, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    User = get_user_model()
    completed_exchanges = Transaction.objects.filter(status='completed').count()

    context = {
        'form': form,
        'page_obj': page_obj,
        'categories': Category.objects.all(),
        'post_types': Post.POST_TYPES,
        'selected_category': selected_category,
        'selected_type': selected_type,
        'search_query': search_query,
        'stats': {
            'active_posts': Post.objects.filter(status='active').count(),
            'members': User.objects.count(),
            'completed_exchanges': completed_exchanges,
            'co2_saved': completed_exchanges * 2,
        },
    }
    return render(request, 'posts/home.html', context)


def post_detail_view(request, pk):
    post = get_object_or_404(
        Post.objects.select_related('user', 'category').prefetch_related('images'),
        pk=pk
    )
    user_transaction = None
    if request.user.is_authenticated and request.user != post.user:
        user_transaction = post.transactions.filter(requester=request.user).first()
    return render(request, 'posts/detail.html', {
        'post': post,
        'user_transaction': user_transaction,
    })


@login_required
def create_post_view(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        category_id = request.POST.get("category")
        post_type = request.POST.get("post_type")
        location = request.POST.get("location", "").strip()
        price = request.POST.get("price", "").strip()
        expire_at = request.POST.get("expire_at", "").strip()

        errors = {}

        if not title:
            errors["title"] = "Title is required."
        if not description:
            errors["description"] = "Description is required."
        if not category_id:
            errors["category"] = "Category is required."
        if not post_type:
            errors["post_type"] = "Post type is required."
        elif post_type not in dict(Post.POST_TYPES):
            errors["post_type"] = "Invalid post type selected."
        if not location:
            errors["location"] = "Location is required."

        category = None
        if category_id:
            try:
                category = Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                errors["category"] = "Invalid category selected."

        parsed_price = None
        if price:
            try:
                parsed_price = float(price)
                if parsed_price < 0:
                    errors["price"] = "Price cannot be negative."
            except ValueError:
                errors["price"] = "Price must be a valid number."

        parsed_expire = None
        if expire_at:
            try:
                parsed_expire = timezone.datetime.fromisoformat(expire_at)
                if timezone.is_naive(parsed_expire):
                    parsed_expire = timezone.make_aware(parsed_expire, timezone.get_current_timezone())
            except ValueError:
                errors["expire_at"] = "Invalid datetime format."

        if errors:
            return JsonResponse({"success": False, "errors": errors}, status=400)

        post = Post.objects.create(
            title=title,
            description=description,
            category=category,
            post_type=post_type,
            user=request.user,
            location=location,
            price=parsed_price,
            expire_at=parsed_expire,
        )

        images = request.FILES.getlist("images")
        for img in images:
            PostImage.objects.create(post=post, image=img)

        messages.success(request, "Your post has been published!")
        return JsonResponse({"success": True, "redirect_url": post.get_absolute_url()})

    categories = Category.objects.all()
    return render(request, "posts/create.html", {
        "categories": categories,
        "post_types": Post.POST_TYPES,
    })


@login_required
def my_posts_view(request):
    posts = Post.objects.filter(user=request.user).select_related('category').prefetch_related('images', 'transactions')
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'posts/my_posts.html', {
        'page_obj': page_obj,
        'posts': page_obj,
        'total_count': posts.count(),
        'active_count': posts.filter(status='active').count(),
        'completed_count': posts.filter(status='completed').count(),
    })


@login_required
def edit_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk, user=request.user)

    if request.method == 'POST':
        form = PostEditForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            images = request.FILES.getlist('images')
            for image in images:
                PostImage.objects.create(post=post, image=image)

            messages.success(request, 'Post updated successfully!')
            return redirect('posts:detail', pk=post.pk)
    else:
        form = PostEditForm(instance=post)

    return render(request, 'posts/edit.html', {'form': form, 'post': post})


@login_required
@require_POST
def remove_post_image_view(request, image_id):
    image = get_object_or_404(PostImage, pk=image_id, post__user=request.user)
    image.delete()
    return JsonResponse({'success': True})


@login_required
@require_POST
def delete_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk, user=request.user)
    post.delete()
    messages.success(request, 'Post deleted successfully.')
    return redirect('posts:my_posts')
