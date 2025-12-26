"""
WSGI config for anime_store project.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anime_store.settings')
application = get_wsgi_application()






