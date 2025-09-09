from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from posts.models import Category, Post, PostImage
from transactions.models import Transaction
from reviews.models import Review
from django.utils import timezone
from datetime import timedelta
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Load demo data for the Community Help Board'

    def handle(self, *args, **options):
        self.stdout.write('Loading demo data...')

        # Create demo users
        users_data = [
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'first_name': 'John',
                'last_name': 'Doe',
                'location': 'New York, NY',
                'phone': '+1234567890'
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'location': 'Los Angeles, CA',
                'phone': '+1234567891'
            },
            {
                'username': 'mike_wilson',
                'email': 'mike@example.com',
                'first_name': 'Mike',
                'last_name': 'Wilson',
                'location': 'Chicago, IL',
                'phone': '+1234567892'
            },
            {
                'username': 'sarah_johnson',
                'email': 'sarah@example.com',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'location': 'Austin, TX',
                'phone': '+1234567893'
            }
        ]

        users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                    'location': user_data['location'],
                    'phone': user_data['phone'],
                    'is_verified': True
                }
            )
            if created:
                user.set_password('demo123')
                user.save()
                self.stdout.write(f'Created user: {user.username}')
            users.append(user)

        # Create categories
        categories_data = [
            {'name': 'Electronics', 'description': 'Phones, laptops, gadgets', 'icon': '📱'},
            {'name': 'Books', 'description': 'Textbooks, novels, magazines', 'icon': '📚'},
            {'name': 'Tools', 'description': 'Power tools, hand tools, equipment', 'icon': '🔧'},
            {'name': 'Sports', 'description': 'Sports equipment and gear', 'icon': '⚽'},
            {'name': 'Furniture', 'description': 'Tables, chairs, home decor', 'icon': '🪑'},
            {'name': 'Clothing', 'description': 'Clothes, shoes, accessories', 'icon': '👕'},
            {'name': 'Kitchen', 'description': 'Appliances, cookware, utensils', 'icon': '🍳'},
            {'name': 'Garden', 'description': 'Plants, tools, outdoor equipment', 'icon': '🌱'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'icon': cat_data['icon']
                }
            )
            if created:
                self.stdout.write(f'Created category: {category.name}')
            categories.append(category)

        # Create demo posts
        posts_data = [
            {
                'title': 'iPhone 13 Pro for Sale',
                'description': 'Excellent condition iPhone 13 Pro, 256GB. Includes original box and charger. No scratches or damage.',
                'post_type': 'sell',
                'price': 650.00,
                'category': 'Electronics'
            },
            {
                'title': 'Need a Drill for Weekend Project',
                'description': 'Looking to borrow a cordless drill for a small home improvement project. Will return by Sunday.',
                'post_type': 'borrow',
                'category': 'Tools'
            },
            {
                'title': 'Lending My Bike',
                'description': 'Mountain bike available for lending. Great for weekend rides or commuting. Helmet included.',
                'post_type': 'lend',
                'category': 'Sports'
            },
            {
                'title': 'Calculus Textbook Available',
                'description': 'Stewart Calculus 8th edition. Perfect condition. Can lend for the semester.',
                'post_type': 'lend',
                'category': 'Books'
            },
            {
                'title': 'Looking for a Coffee Table',
                'description': 'Need a coffee table for my new apartment. Preferably wood or glass. Can pick up.',
                'post_type': 'request',
                'category': 'Furniture'
            },
            {
                'title': 'Gaming Chair for Sale',
                'description': 'Ergonomic gaming chair, barely used. Very comfortable for long gaming sessions.',
                'post_type': 'sell',
                'price': 150.00,
                'category': 'Furniture'
            },
            {
                'title': 'Instant Pot Available',
                'description': 'Lending my Instant Pot 6-quart. Great for meal prep and quick cooking.',
                'post_type': 'lend',
                'category': 'Kitchen'
            },
            {
                'title': 'Need Winter Jacket',
                'description': 'Looking for a winter jacket, size M. Temporary need for a ski trip.',
                'post_type': 'borrow',
                'category': 'Clothing'
            }
        ]

        posts = []
        for i, post_data in enumerate(posts_data):
            category = Category.objects.get(name=post_data['category'])
            user = users[i % len(users)]
            
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'description': post_data['description'],
                    'category': category,
                    'post_type': post_data['post_type'],
                    'user': user,
                    'location': user.location,
                    'price': post_data.get('price'),
                    'status': 'active'
                }
            )
            if created:
                self.stdout.write(f'Created post: {post.title}')
            posts.append(post)

        # Create some transactions
        if len(posts) >= 2 and len(users) >= 2:
            # Create a completed transaction
            transaction1 = Transaction.objects.create(
                post=posts[0],  # iPhone for sale
                requester=users[1],
                owner=posts[0].user,
                status='completed',
                message='Hi, I\'m interested in buying your iPhone. Is it still available?',
                completed_at=timezone.now() - timedelta(days=5)
            )
            
            # Create a review for the completed transaction
            Review.objects.create(
                transaction=transaction1,
                reviewer=users[1],
                reviewed_user=posts[0].user,
                rating=5,
                comment='Great seller! iPhone was exactly as described. Fast and smooth transaction.'
            )
            
            Review.objects.create(
                transaction=transaction1,
                reviewer=posts[0].user,
                reviewed_user=users[1],
                rating=5,
                comment='Excellent buyer! Quick payment and easy to work with.'
            )

            # Create a pending transaction
            Transaction.objects.create(
                post=posts[2],  # Bike lending
                requester=users[2],
                owner=posts[2].user,
                status='pending',
                message='Hi! I\'d love to borrow your bike for the weekend. I\'m an experienced rider.'
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded demo data!')
        )
        self.stdout.write('Demo users created with password: demo123')
        self.stdout.write('- john_doe')
        self.stdout.write('- jane_smith') 
        self.stdout.write('- mike_wilson')
        self.stdout.write('- sarah_johnson')
