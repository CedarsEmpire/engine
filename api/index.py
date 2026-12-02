import os
import sys

# Add repo root to path so Python can find cedars_empire/
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cedars_empire.settings')

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
