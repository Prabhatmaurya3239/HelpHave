from django import template
from django.contrib import messages


register = template.Library()



@register.simple_tag
def get_unread_count(post, user):
    """
    Returns the number of unread messages for a post for the current user.
    """
    return post.messages.filter(is_read=False).exclude(sender=user).count()
