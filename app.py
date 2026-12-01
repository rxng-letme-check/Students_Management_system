"""
Application entry-point alias for cloud platforms that look for `app.py`
(Vercel, Render with `gunicorn app:app`, ...).

It only re-exports the WSGI application. No migrations or seeding happen here.
"""
from student_system.wsgi import application  # noqa: F401

app = application
