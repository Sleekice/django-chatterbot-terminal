"""Minimal local Django settings for the MSCS 633 chatbot assignment."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'local-development-only-not-for-production')
DEBUG = os.environ.get('DJANGO_DEBUG', '0') == '1'
ALLOWED_HOSTS = ['localhost', '127.0.0.1']
INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'chat',
    'chatterbot.ext.django_chatterbot',
]
MIDDLEWARE = []
ROOT_URLCONF = 'botproject.urls'
TEMPLATES = []
WSGI_APPLICATION = 'botproject.wsgi.application'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
USE_TZ = True
# Django ORM is used for the bot's learned statements and responses.
CHATTERBOT = {
    'name': 'Cumberlands Terminal Bot',
    'storage_adapter': 'chatterbot.storage.DjangoStorageAdapter',
    'logic_adapters': [
        {'import_path': 'chatterbot.logic.BestMatch',
         'default_response': "I'm not sure how to respond yet. Please try another question.",
         'maximum_similarity_threshold': 0.90},
    ],
    'read_only': True,
}
