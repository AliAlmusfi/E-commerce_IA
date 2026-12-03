import os
from celery import Celery
from celery.signals import task_prerun
from tools.logging.context import set_correlation_id

os.environ.setdefault('DJANGO_SETTINGS_MODULE' , 'e_commerce.settings')
app = Celery('e_commerce')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

@task_prerun.connect
def inject_correlation_id_to_task(task_id=None, task=None, *args, **kwargs):
    # Pull the custom header we set in Django
    print(f"DEBUG CELERY: Incoming headers for task {task.name}: {task.request.headers}")
    corr_id = task.request.headers.get("x-correlation-id", "unknown")
    print(f"DEBUG CELERY: Setting correlation_id to: {corr_id}")
    # Set it in the worker's ContextVar
    set_correlation_id(corr_id)