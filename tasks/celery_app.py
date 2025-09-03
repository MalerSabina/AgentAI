from celery import Celery
from config.celery_config import get_celery_config

# Create Celery instance
celery_app = Celery('agent_tasks')

# Load configuration
celery_app.config_from_object(get_celery_config())

# Auto-discover tasks
celery_app.autodiscover_tasks(['tasks'])