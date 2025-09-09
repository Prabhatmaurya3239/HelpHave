from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.contrib.auth import get_user_model
import subprocess
import sys
import os

class Command(BaseCommand):
    help = 'Complete setup of the Community Help Board application'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 Setting up Community Help Board...'))
        
        # Install dependencies
        self.stdout.write('📦 Installing dependencies...')
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', 
                                 'django==4.2.7', 'pillow', 'django-tailwind'])
        except subprocess.CalledProcessError:
            self.stdout.write(self.style.WARNING('Dependencies might already be installed'))

        # Install Tailwind
        self.stdout.write('🎨 Installing Tailwind CSS...')
        try:
            call_command('tailwind', 'install')
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Tailwind install: {e}'))

        # Run migrations
        self.stdout.write('🗄️ Running database migrations...')
        call_command('migrate')

        # Create superuser
        self.stdout.write('👤 Creating superuser...')
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser created: admin/admin123'))
        else:
            self.stdout.write(self.style.WARNING('Superuser already exists'))

        # Load demo data
        self.stdout.write('📊 Loading demo data...')
        try:
            call_command('loaddemo')
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Demo data: {e}'))

        self.stdout.write(self.style.SUCCESS('✅ Setup complete!'))
        self.stdout.write('')
        self.stdout.write('🎯 To start the application, run:')
        self.stdout.write('   python manage.py rundev')
        self.stdout.write('')
        self.stdout.write('📝 Login credentials:')
        self.stdout.write('   Admin: admin/admin123')
        self.stdout.write('   Demo users: john_doe/demo123, jane_smith/demo123')
