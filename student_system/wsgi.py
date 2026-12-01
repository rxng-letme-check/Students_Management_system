"""
WSGI config for student_system project.

It exposes the WSGI callable as a module-level variable named ``application``.

IMPORTANT: this module must stay free of side effects. Do NOT run migrate /
collectstatic / seeding here: on serverless platforms (Vercel) this code runs on
every cold start, the filesystem is read-only, and it would slow down or break
requests. Run those commands once from your computer or in the build step
(see DEPLOY_VERCEL.md).

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_system.settings')

application = get_wsgi_application()

# Alias used by some platforms (Vercel / Render / `gunicorn app:app`).
app = application
