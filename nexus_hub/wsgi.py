"""
WSGI config for nexus_hub project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nexus_hub.settings')

application = get_wsgi_application()
app = application

# Automated Vercel Cold Start Setup Hooks
if os.environ.get('VERCEL'):
    # 1. Database Schema & Mock Data Initialization
    db_path = '/tmp/db.sqlite3'
    if not os.path.exists(db_path):
        print("Vercel Cold Start: Initializing ephemeral database...")
        try:
            call_command('migrate', interactive=False)
            call_command('seed_db', interactive=False)
            print("Vercel Cold Start: Ephemeral database initialization complete.")
        except Exception as e:
            print(f"Error seeding database: {e}")

    # 2. Static Asset Collection
    static_path = '/tmp/staticfiles'
    if not os.path.exists(static_path):
        print("Vercel Cold Start: Compiling static files...")
        try:
            call_command('collectstatic', interactive=False)
            print("Vercel Cold Start: Static files compilation complete.")
        except Exception as e:
            print(f"Error collecting static assets: {e}")

