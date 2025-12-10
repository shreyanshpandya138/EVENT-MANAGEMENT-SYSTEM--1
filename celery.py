from __future__ import absolute_import
import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ems_project.settings")
app = Celery("ems_project")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
