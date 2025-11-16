"""
Celery application configuration
"""
from celery import Celery
from celery.schedules import crontab
from core.config import settings

# Criar instância do Celery
celery_app = Celery(
    "ia_personal",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=[
        "core.tasks",
        "services.voice.tasks",
        "services.proactive.tasks",
        "ml.learning.tasks",
    ]
)

# Configurações do Celery
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="America/Sao_Paulo",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutos
    task_soft_time_limit=25 * 60,  # 25 minutos
    worker_prefetch_multiplier=4,
    worker_max_tasks_per_child=1000,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    result_expires=3600,  # 1 hora
    task_compression="gzip",
    result_compression="gzip",
)

# Agendamento de tarefas periódicas
celery_app.conf.beat_schedule = {
    # Verificação de rotinas aprendidas a cada hora
    "check-learned-routines": {
        "task": "ml.learning.tasks.check_routine_patterns",
        "schedule": crontab(minute=0),  # A cada hora
    },

    # Análise de contexto a cada 10 minutos
    "analyze-context": {
        "task": "services.proactive.tasks.analyze_context",
        "schedule": 600.0,  # 10 minutos
    },

    # Saudação matinal
    "morning-greeting": {
        "task": "services.proactive.tasks.morning_greeting",
        "schedule": crontab(
            hour=int(settings.MORNING_GREETING_TIME.split(":")[0]),
            minute=int(settings.MORNING_GREETING_TIME.split(":")[1])
        ),
    },

    # Health check do sistema a cada 5 minutos
    "system-health-check": {
        "task": "core.tasks.health_check",
        "schedule": 300.0,  # 5 minutos
    },

    # Limpeza de cache antiga a cada 6 horas
    "cleanup-old-cache": {
        "task": "core.tasks.cleanup_cache",
        "schedule": crontab(minute=0, hour="*/6"),
    },

    # Auto-monitoramento e análise de performance
    "self-monitoring": {
        "task": "core.tasks.self_monitoring_analysis",
        "schedule": float(settings.PERFORMANCE_CHECK_INTERVAL),
    },
}

# Configuração de filas
celery_app.conf.task_routes = {
    "core.tasks.*": {"queue": "default"},
    "services.voice.tasks.*": {"queue": "voice"},
    "services.proactive.tasks.*": {"queue": "proactive"},
    "ml.learning.tasks.*": {"queue": "learning"},
}

# Configuração de prioridades
celery_app.conf.task_default_priority = 5
celery_app.conf.task_queue_max_priority = 10

if __name__ == "__main__":
    celery_app.start()
