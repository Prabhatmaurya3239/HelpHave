from django.core.management.base import BaseCommand
from django.core.management import call_command


class Command(BaseCommand):
    help = 'Start the Django development server'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting HelpHave development server at http://127.0.0.1:8000 ...'))
        call_command('runserver', '127.0.0.1:8000')
