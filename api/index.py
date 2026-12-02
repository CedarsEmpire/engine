import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cedars_empire.settings')

_django_app = None
_django_error = None

try:
    from django.core.wsgi import get_wsgi_application
    _django_app = get_wsgi_application()
except Exception:
    _django_error = traceback.format_exc()
    print(_django_error)

def app(environ, start_response):
    # If Django loaded OK, use it
    if _django_app is not None:
        return _django_app(environ, start_response)

    # If Django crashed, show the REAL error on the page
    start_response('500 Internal Server Error', [('Content-Type', 'text/plain')])
    body = f"DJANGO CRASH REASON:\n\n{_django_error}"
    return [body.encode()]
