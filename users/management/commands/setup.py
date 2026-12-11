from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = 'Complete setup of the Community Help Board application'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Setting up HelpHave - Community Help Board...'))

        # Run migrations
        self.stdout.write('Running database migrations...')
        call_command('migrate')

        # Create superuser
        self.stdout.write('Ensuring admin superuser exists...')
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@helphave.local', 'admin123')
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))
        else:
            self.stdout.write(self.style.WARNING('Superuser already exists'))

        # Load demo data
        self.stdout.write('Loading demo data...')
        call_command('loaddemo')

        self.stdout.write(self.style.SUCCESS('Setup complete!'))
        self.stdout.write('Start server: python manage.py runserver')
        self.stdout.write('Demo accounts: john_doe / demo123, jane_smith / demo123')
