from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import Message, ChatNotification
from .forms import MessageForm
from posts.models import Post


@login_required
def post_chat_view(request, post_id):
    post = get_object_or_404(Post, pk=post_id)

    # Only post owner and people who have requested can chat
    has_permission = (
        request.user == post.user or
        post.transactions.filter(requester=request.user).exists()
    )

    if not has_permission:
        messages.error(request, "You don't have permission to chat about this post. Send a request first to start chatting!")
        return redirect('posts:detail', pk=post.pk)

    chat_messages = Message.objects.filter(post=post).select_related('sender')

    # Mark messages from others as read for current user
    Message.objects.filter(post=post).exclude(sender=request.user).update(is_read=True)
    ChatNotification.objects.filter(
        user=request.user,
        message__post=post,
        is_read=False
    ).update(is_read=True)

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.post = post
            message.sender = request.user
            message.save()

            participants = set()
            participants.add(post.user.id)
            participants.update(post.transactions.values_list('requester', flat=True))
            participants.discard(request.user.id)

            for participant_id in participants:
                ChatNotification.objects.get_or_create(
                    user_id=participant_id,
                    message=message
                )

            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message_id': message.id})

            return redirect('chat:post_chat', post_id=post.pk)
    else:
        form = MessageForm()

    return render(request, 'chat/post_chat.html', {
        'post': post,
        'messages': chat_messages,
        'form': form
    })


@login_required
def my_chats_view(request):
    posts_with_messages = Post.objects.filter(
        Q(messages__sender=request.user) |
        Q(user=request.user, messages__isnull=False) |
        Q(transactions__requester=request.user, messages__isnull=False)
    ).distinct().select_related('user', 'category').prefetch_related('messages__sender')

    return render(request, 'chat/my_chats.html', {'posts': posts_with_messages})


@login_required
def get_unread_count(request):
    count = ChatNotification.objects.filter(user=request.user, is_read=False).count()
    return JsonResponse({'count': count})


@login_required
def get_notifications(request):
    notifications = ChatNotification.objects.filter(
        user=request.user,
        is_read=False
    ).select_related('message__sender', 'message__post')[:5]

    data = []
    for notification in notifications:
        data.append({
            'id': notification.id,
            'sender': notification.message.sender.username,
            'post_title': notification.message.post.title,
            'content': notification.message.content[:50],
            'created_at': notification.created_at.strftime('%H:%M'),
            'post_id': notification.message.post.id
        })

    return JsonResponse({'notifications': data})


@login_required
def get_new_messages(request, post_id):
    post = get_object_or_404(Post, pk=post_id)

    has_permission = (
        request.user == post.user or
        post.transactions.filter(requester=request.user).exists()
    )

    if not has_permission:
        return JsonResponse({'error': 'Permission denied'}, status=403)

    try:
        after_id = int(request.GET.get('after', 0))
    except (TypeError, ValueError):
        after_id = 0

    new_messages = Message.objects.filter(
        post=post,
        id__gt=after_id
    ).select_related('sender').order_by('created_at')

    # Mark incoming messages as read when actively polling this chat
    new_messages.exclude(sender=request.user).update(is_read=True)
    ChatNotification.objects.filter(
        user=request.user,
        message__post=post,
        is_read=False
    ).update(is_read=True)

    data = []
    for message in new_messages:
        data.append({
            'id': message.id,
            'sender_username': message.sender.username,
            'content': message.content,
            'created_at': message.created_at.strftime('%b %d, %H:%M'),
            'is_read': message.is_read
        })

    return JsonResponse({'messages': data})
