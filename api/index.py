import os, sys, traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cedars_empire.settings')

try:
    from django.core.wsgi import get_wsgi_application
    app = get_wsgi_application()
except Exception as e:
    # If Django crashes, show the error instead of generic 500
    error_text = traceback.format_exc()
    print(error_text)

    def app(environ, start_response):
        start_response('500 Internal Server Error', [('Content-Type', 'text/plain')])
        return [f"DJANGO CRASH REASON:\n\n{error_text}".encode()]
