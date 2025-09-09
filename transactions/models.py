from django.db import models
from django.contrib.auth import get_user_model
from posts.models import Post

User = get_user_model()

class Transaction(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='transactions')
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requested_transactions')
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_transactions')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['post', 'requester']

    def __str__(self):
        return f"{self.requester.username} -> {self.post.title} ({self.status})"

    @property
    def can_be_accepted(self):
        return self.status == 'pending'

    @property
    def can_be_completed(self):
        return self.status == 'accepted'
