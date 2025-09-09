"""
WSGI config for community_help_board project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'community_help_board.settings')

application = get_wsgi_application()
