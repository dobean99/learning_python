from celery import Celery
from .config import settings

celery = Celery(
    "fastapi_essentials",
    broker=settings.broker_url,
    backend=settings.result_backend,
)

celery.conf.update(
    task_always_eager=settings.celery_always_eager,  # handy for local quick tests
    timezone=settings.celery_timezone,
    enable_utc=False,  # respect provided timezone
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    beat_schedule={
        # Example periodic task (every 5 minutes)
        "recalc-every-5min": {
            "task": "app.tasks.recalculate_inventory",
            "schedule": 300.0,
            "args": [],
        }
    },
)
