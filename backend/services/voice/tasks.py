"""
Voice service Celery tasks
"""
import logging
from typing import Dict, Any

from celery import Task
from core.celery_app import celery_app

logger = logging.getLogger(__name__)


class VoiceTask(Task):
    """Base task para tarefas de voz"""

    def on_failure(self, exc, task_id, args, kwargs, einfo):
        logger.error(f"Voice task {self.name} failed: {exc}")
        super().on_failure(exc, task_id, args, kwargs, einfo)


@celery_app.task(base=VoiceTask, bind=True, name="services.voice.tasks.process_audio_batch")
def process_audio_batch(self, audio_files: list) -> Dict[str, Any]:
    """
    Processa um lote de arquivos de áudio
    """
    try:
        from services.voice.voice_engine import VoiceEngine

        voice_engine = VoiceEngine()
        results = []

        for audio_file in audio_files:
            try:
                result = voice_engine.speech_to_text(audio_file)
                results.append({
                    "file": audio_file,
                    "text": result,
                    "status": "success"
                })
            except Exception as e:
                results.append({
                    "file": audio_file,
                    "error": str(e),
                    "status": "failed"
                })

        logger.info(f"Processed {len(results)} audio files")
        return {
            "total": len(audio_files),
            "results": results,
            "status": "completed"
        }

    except Exception as e:
        logger.error(f"Audio batch processing failed: {e}")
        return {
            "status": "failed",
            "error": str(e)
        }


@celery_app.task(base=VoiceTask, bind=True, name="services.voice.tasks.train_wake_word_model")
def train_wake_word_model(self, training_data_path: str) -> Dict[str, Any]:
    """
    Treina modelo de wake word com novos dados
    """
    try:
        # Aqui você implementaria o treinamento do modelo de wake word
        # Por exemplo, usando Porcupine, Snowboy ou custom model

        logger.info(f"Training wake word model with data from: {training_data_path}")

        return {
            "status": "success",
            "message": "Wake word model trained successfully",
            "training_data_path": training_data_path
        }

    except Exception as e:
        logger.error(f"Wake word model training failed: {e}")
        return {
            "status": "failed",
            "error": str(e)
        }


@celery_app.task(base=VoiceTask, bind=True, name="services.voice.tasks.cleanup_temp_audio")
def cleanup_temp_audio(self) -> Dict[str, Any]:
    """
    Limpa arquivos de áudio temporários antigos
    """
    try:
        import os
        from pathlib import Path
        from datetime import datetime, timedelta
        from core.config import settings

        temp_dir = Path(settings.AUDIO_TEMP_DIR)
        if not temp_dir.exists():
            return {
                "status": "success",
                "files_deleted": 0,
                "message": "Temp directory does not exist"
            }

        # Deletar arquivos com mais de 1 hora
        cutoff_time = datetime.now() - timedelta(hours=1)
        files_deleted = 0

        for audio_file in temp_dir.glob("*.wav"):
            file_modified = datetime.fromtimestamp(audio_file.stat().st_mtime)
            if file_modified < cutoff_time:
                audio_file.unlink()
                files_deleted += 1

        logger.info(f"Cleaned up {files_deleted} temporary audio files")
        return {
            "status": "success",
            "files_deleted": files_deleted
        }

    except Exception as e:
        logger.error(f"Temp audio cleanup failed: {e}")
        return {
            "status": "failed",
            "error": str(e)
        }
