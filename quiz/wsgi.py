import os
from django.core.wsgi import get_wsgi_application
from whitenoise import WhiteNoise

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quiz.settings')

application = get_wsgi_application()

# Ensure database migrations & admin user are applied on startup (handles Render deploys without ./build.sh)
if os.environ.get('SKIP_AUTO_MIGRATE') != '1':
    try:
        from django.core.management import call_command
        call_command('migrate', interactive=False, verbosity=0)
        call_command('ensure_admin', verbosity=0)
    except Exception as exc:
        print(f"[WSGI Startup Warning] Auto-migrate skipped: {exc}")

application = WhiteNoise(application)
