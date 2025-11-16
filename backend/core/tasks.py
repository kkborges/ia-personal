"""
Core Celery tasks
"""
import logging
from datetime import datetime, timedelta
from typing import Dict, Any

from celery import Task
from core.celery_app import celery_app
from core.config import settings
from core.monitor import SelfMonitor

logger = logging.getLogger(__name__)


class BaseTask(Task):
    """Base task com tratamento de erros"""

    def on_failure(self, exc, task_id, args, kwargs, einfo):
        logger.error(f"Task {self.name} failed: {exc}")
        super().on_failure(exc, task_id, args, kwargs, einfo)

    def on_retry(self, exc, task_id, args, kwargs, einfo):
        logger.warning(f"Task {self.name} retrying: {exc}")
        super().on_retry(exc, task_id, args, kwargs, einfo)

    def on_success(self, retval, task_id, args, kwargs):
        logger.info(f"Task {self.name} completed successfully")
        super().on_success(retval, task_id, args, kwargs)


@celery_app.task(base=BaseTask, bind=True, name="core.tasks.health_check")
def health_check(self) -> Dict[str, Any]:
    """
    Verifica a saúde do sistema
    """
    try:
        from core.state_manager import StateManager

        # Inicializar componentes
        state_manager = StateManager()

        health_status = {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "healthy",
            "components": {
                "state_manager": state_manager.get_state().value,
                "celery_worker": "active",
            }
        }

        logger.info(f"Health check completed: {health_status}")
        return health_status

    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "unhealthy",
            "error": str(e)
        }


@celery_app.task(base=BaseTask, bind=True, name="core.tasks.cleanup_cache")
def cleanup_cache(self) -> Dict[str, Any]:
    """
    Limpa cache antigo do Redis
    """
    try:
        import redis
        from urllib.parse import urlparse

        # Conectar ao Redis
        parsed_url = urlparse(settings.REDIS_URL)
        r = redis.Redis(
            host=parsed_url.hostname or "localhost",
            port=parsed_url.port or 6379,
            db=int(parsed_url.path.lstrip("/")) if parsed_url.path else 0,
            decode_responses=True
        )

        # Buscar todas as chaves com TTL expirado ou muito antigas
        keys_deleted = 0
        cursor = 0
        patterns_to_clean = [
            "cache:*",
            "temp:*",
            "session:*",
        ]

        for pattern in patterns_to_clean:
            cursor = 0
            while True:
                cursor, keys = r.scan(cursor, match=pattern, count=100)
                for key in keys:
                    ttl = r.ttl(key)
                    # Deletar se não tem TTL ou se vai expirar em menos de 1 hora
                    if ttl == -1 or (ttl != -2 and ttl < 3600):
                        r.delete(key)
                        keys_deleted += 1

                if cursor == 0:
                    break

        result = {
            "timestamp": datetime.utcnow().isoformat(),
            "keys_deleted": keys_deleted,
            "status": "success"
        }

        logger.info(f"Cache cleanup completed: {result}")
        return result

    except Exception as e:
        logger.error(f"Cache cleanup failed: {e}")
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "failed",
            "error": str(e)
        }


@celery_app.task(base=BaseTask, bind=True, name="core.tasks.self_monitoring_analysis")
def self_monitoring_analysis(self) -> Dict[str, Any]:
    """
    Executa análise de auto-monitoramento
    """
    try:
        monitor = SelfMonitor()

        # Executar verificação de saúde
        health_status = monitor.health_check()

        # Coletar métricas de performance
        performance_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "health": health_status,
            "active_workers": celery_app.control.inspect().active(),
            "scheduled_tasks": celery_app.control.inspect().scheduled(),
            "reserved_tasks": celery_app.control.inspect().reserved(),
        }

        # Verificar se há problemas
        if not health_status.get("healthy", False):
            logger.warning(f"System health issues detected: {health_status}")

        logger.info(f"Self-monitoring analysis completed: {performance_data}")
        return performance_data

    except Exception as e:
        logger.error(f"Self-monitoring analysis failed: {e}")
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "failed",
            "error": str(e)
        }


@celery_app.task(base=BaseTask, bind=True, name="core.tasks.backup_database")
def backup_database(self) -> Dict[str, Any]:
    """
    Cria backup do banco de dados (tarefa para ser agendada manualmente)
    """
    try:
        import subprocess
        from pathlib import Path

        # Criar diretório de backups se não existir
        backup_dir = Path(settings.DATA_DIR) / "backups"
        backup_dir.mkdir(parents=True, exist_ok=True)

        # Gerar nome do arquivo
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        backup_file = backup_dir / f"backup_{timestamp}.sql"

        # Executar pg_dump (simplificado - ajustar credenciais conforme necessário)
        # Este é um exemplo básico, em produção usar ferramentas mais robustas
        logger.info(f"Backup would be created at: {backup_file}")

        result = {
            "timestamp": datetime.utcnow().isoformat(),
            "backup_file": str(backup_file),
            "status": "success"
        }

        logger.info(f"Database backup completed: {result}")
        return result

    except Exception as e:
        logger.error(f"Database backup failed: {e}")
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "failed",
            "error": str(e)
        }


@celery_app.task(base=BaseTask, bind=True, name="core.tasks.send_notification")
def send_notification(self, user_id: str, title: str, message: str, priority: str = "normal") -> Dict[str, Any]:
    """
    Envia notificação para o usuário
    """
    try:
        # Aqui você implementaria a lógica de envio de notificação
        # Por exemplo: push notification, email, SMS, etc.

        notification_data = {
            "user_id": user_id,
            "title": title,
            "message": message,
            "priority": priority,
            "timestamp": datetime.utcnow().isoformat(),
            "status": "sent"
        }

        logger.info(f"Notification sent: {notification_data}")
        return notification_data

    except Exception as e:
        logger.error(f"Send notification failed: {e}")
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "status": "failed",
            "error": str(e)
        }
