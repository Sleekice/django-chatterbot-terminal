"""WSGI entry point, included for standard Django project structure."""
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'botproject.settings')
application = get_wsgi_application()
