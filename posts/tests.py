from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from chat.models import ChatNotification, Message
from posts.models import Category, Post
from reviews.models import Review
from transactions.models import Transaction

User = get_user_model()


class HelpHaveCoreTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username='owner_user',
            password='password123',
            first_name='Owner',
            last_name='User',
            location='Noida',
        )
        self.requester = User.objects.create_user(
            username='req_user',
            password='password123',
            first_name='Requester',
            last_name='User',
            location='Delhi',
        )
        self.category = Category.objects.create(
            name='Tools',
            description='Tools & Gear',
            icon='fas fa-tools',
        )
        self.post = Post.objects.create(
            title='Cordless Drill',
            description='Available for weekend DIY projects',
            category=self.category,
            post_type='lend',
            user=self.owner,
            location='Sector 62',
            status='active',
        )

    def test_health_check_and_home_page(self):
        health = self.client.get(reverse('health_check'))
        self.assertEqual(health.status_code, 200)
        self.assertEqual(health.json()['status'], 'ok')

        home = self.client.get(reverse('posts:home'))
        self.assertEqual(home.status_code, 200)
        self.assertContains(home, 'Cordless Drill')

        filtered = self.client.get(reverse('posts:home'), {'post_type': 'lend', 'search': 'Drill'})
        self.assertEqual(filtered.status_code, 200)
        self.assertContains(filtered, 'Cordless Drill')

    def test_create_edit_my_posts_and_delete(self):
        self.client.login(username='owner_user', password='password123')

        create_resp = self.client.post(
            reverse('posts:create'),
            {
                'title': 'Python Book',
                'description': 'Clean edition',
                'category': self.category.id,
                'post_type': 'sell',
                'location': 'Noida',
                'price': '250',
            },
        )
        self.assertEqual(create_resp.status_code, 200)
        self.assertTrue(create_resp.json()['success'])
        new_post = Post.objects.get(title='Python Book')

        my_posts_resp = self.client.get(reverse('posts:my_posts'))
        self.assertEqual(my_posts_resp.status_code, 200)
        self.assertContains(my_posts_resp, 'Python Book')

        edit_resp = self.client.post(
            reverse('posts:edit', kwargs={'pk': new_post.pk}),
            {
                'title': 'Python Book Updated',
                'description': 'Clean edition',
                'category': self.category.id,
                'post_type': 'sell',
                'status': 'active',
                'location': 'Noida',
                'price': '200',
            },
        )
        self.assertRedirects(edit_resp, reverse('posts:detail', kwargs={'pk': new_post.pk}))
        new_post.refresh_from_db()
        self.assertEqual(new_post.title, 'Python Book Updated')

        del_resp = self.client.post(reverse('posts:delete', kwargs={'pk': new_post.pk}))
        self.assertRedirects(del_resp, reverse('posts:my_posts'))
        self.assertFalse(Post.objects.filter(pk=new_post.pk).exists())

    def test_transaction_chat_notification_and_review_flow(self):
        # Requester requests item
        self.client.login(username='req_user', password='password123')
        req_resp = self.client.post(
            reverse('transactions:request', kwargs={'post_id': self.post.pk}),
            {'message': 'Can I borrow this Saturday?'},
        )
        self.assertRedirects(req_resp, reverse('posts:detail', kwargs={'pk': self.post.pk}))
        tx = Transaction.objects.get(post=self.post, requester=self.requester)

        # Requester sends chat message -> owner gets ChatNotification (regression test)
        chat_resp = self.client.post(
            reverse('chat:post_chat', kwargs={'post_id': self.post.pk}),
            {'content': 'Hello, is Saturday fine?'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(chat_resp.status_code, 200)
        self.assertTrue(chat_resp.json()['success'])
        self.assertEqual(ChatNotification.objects.filter(user=self.owner, is_read=False).count(), 1)
        self.assertEqual(ChatNotification.objects.filter(user=self.requester).count(), 0)

        # Owner checks unread count, accepts & completes transaction
        self.client.login(username='owner_user', password='password123')
        unread = self.client.get(reverse('chat:unread_count'))
        self.assertEqual(unread.json()['count'], 1)

        self.client.get(reverse('transactions:accept', kwargs={'transaction_id': tx.pk}))
        tx.refresh_from_db()
        self.assertEqual(tx.status, 'accepted')

        self.client.get(reverse('transactions:complete', kwargs={'transaction_id': tx.pk}))
        tx.refresh_from_db()
        self.assertEqual(tx.status, 'completed')

        # Owner leaves review
        rev_resp = self.client.post(
            reverse('reviews:create', kwargs={'transaction_id': tx.pk}),
            {'rating': 5, 'comment': 'Great borrower!'},
        )
        self.assertRedirects(rev_resp, reverse('transactions:my_transactions'))
        self.assertEqual(Review.objects.filter(reviewed_user=self.requester).count(), 1)

        # Public profile and reviews page
        prof_resp = self.client.get(reverse('users:user_profile', kwargs={'user_id': self.requester.pk}))
        self.assertEqual(prof_resp.status_code, 200)
        reviews_resp = self.client.get(reverse('reviews:user_reviews', kwargs={'user_id': self.requester.pk}))
        self.assertEqual(reviews_resp.status_code, 200)
        self.assertContains(reviews_resp, 'Great borrower!')

        dash_resp = self.client.get(reverse('dashboard:dashboard'))
        self.assertEqual(dash_resp.status_code, 200)

    def test_loaddemo_is_idempotent(self):
        call_command('loaddemo')
        first_posts = Post.objects.count()
        first_users = User.objects.count()
        call_command('loaddemo')
        self.assertEqual(Post.objects.count(), first_posts)
        self.assertEqual(User.objects.count(), first_users)
