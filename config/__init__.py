from .celery import app as celery_app

# django should load celery on startup
__all__ = ("celery_app",)
