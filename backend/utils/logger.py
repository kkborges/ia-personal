"""
Logging configuration with structured logging
"""
import logging
import sys
from pathlib import Path
from pythonjsonlogger import jsonlogger

from core.config import settings


def setup_logging():
    """Configure logging for the application"""

    # Create logs directory
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, settings.LOG_LEVEL))

    # Remove existing handlers
    root_logger.handlers.clear()

    # Console handler with JSON formatter
    console_handler = logging.StreamHandler(sys.stdout)
    console_formatter = jsonlogger.JsonFormatter(
        fmt='%(asctime)s %(name)s %(levelname)s %(message)s',
        rename_fields={'asctime': 'timestamp', 'levelname': 'level', 'name': 'logger'}
    )
    console_handler.setFormatter(console_formatter)
    root_logger.addHandler(console_handler)

    # File handler
    if settings.ENVIRONMENT == "production":
        file_handler = logging.FileHandler(
            log_dir / "ia-personal.log",
            encoding='utf-8'
        )
        file_handler.setFormatter(console_formatter)
        root_logger.addHandler(file_handler)

    # Suppress noisy loggers
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

    logging.info("Logging configured", extra={
        "environment": settings.ENVIRONMENT,
        "log_level": settings.LOG_LEVEL
    })


class LoggerMixin:
    """Mixin to add logger to classes"""

    @property
    def logger(self):
        if not hasattr(self, '_logger'):
            self._logger = logging.getLogger(self.__class__.__name__)
        return self._logger
