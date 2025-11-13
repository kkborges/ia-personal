"""
Voice Engine - Sistema de processamento de voz (STT/TTS)
Gerencia reconhecimento de voz, síntese de fala e detecção de atividade vocal
"""
import asyncio
import logging
import io
import tempfile
from typing import Optional, Dict
from datetime import datetime

from core.config import settings


logger = logging.getLogger(__name__)


class VoiceEngine:
    """Engine de processamento de voz"""

    def __init__(self):
        self.whisper_model = None
        self.tts_engine = None
        self.vad = None
        self.is_initialized = False

        logger.info("VoiceEngine initializing...")

    async def initialize(self):
        """Inicializa os modelos de voz"""
        try:
            # Inicializar Whisper para STT
            await self._init_whisper()

            # Inicializar TTS
            await self._init_tts()

            # Inicializar VAD (Voice Activity Detection)
            await self._init_vad()

            self.is_initialized = True
            logger.info("✓ VoiceEngine initialized successfully")

        except Exception as e:
            logger.error(f"Error initializing VoiceEngine: {e}", exc_info=True)
            raise

    async def _init_whisper(self):
        """Inicializa modelo Whisper"""
        try:
            import whisper

            logger.info(f"Loading Whisper model: {settings.WHISPER_MODEL}")
            self.whisper_model = whisper.load_model(settings.WHISPER_MODEL)
            logger.info("✓ Whisper model loaded")

        except Exception as e:
            logger.error(f"Error loading Whisper: {e}")
            # Fallback para modo offline ou outro engine
            self.whisper_model = None

    async def _init_tts(self):
        """Inicializa Text-to-Speech"""
        try:
            if settings.TTS_ENGINE == "openai":
                from openai import AsyncOpenAI
                self.tts_engine = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
                logger.info("✓ OpenAI TTS initialized")

            elif settings.TTS_ENGINE == "google":
                from google.cloud import texttospeech
                self.tts_engine = texttospeech.TextToSpeechClient()
                logger.info("✓ Google TTS initialized")

            else:
                logger.warning(f"Unknown TTS engine: {settings.TTS_ENGINE}")

        except Exception as e:
            logger.error(f"Error initializing TTS: {e}")
            self.tts_engine = None

    async def _init_vad(self):
        """Inicializa Voice Activity Detection"""
        try:
            import webrtcvad
            self.vad = webrtcvad.Vad(settings.VAD_SENSITIVITY)
            logger.info("✓ VAD initialized")

        except Exception as e:
            logger.error(f"Error initializing VAD: {e}")
            self.vad = None

    async def process_audio(self, audio_data: bytes) -> Optional[Dict]:
        """
        Processa áudio recebido

        Args:
            audio_data: Dados de áudio em bytes

        Returns:
            Dict com resultado do processamento ou None
        """
        if not self.is_initialized:
            await self.initialize()

        try:
            start_time = datetime.now()

            # Detectar atividade de voz
            has_voice = await self._detect_voice_activity(audio_data)
            if not has_voice:
                logger.debug("No voice activity detected")
                return None

            # Converter fala em texto (STT)
            text = await self.speech_to_text(audio_data)
            if not text:
                return None

            logger.info(f"Transcribed: {text}")

            # Verificar wake word
            if not self._check_wake_word(text):
                logger.debug("Wake word not detected")
                return None

            # Processar comando
            # TODO: Integrar com NLU e processamento de intenções
            response_text = await self._process_command(text)

            # Converter resposta em áudio (TTS)
            audio_response = await self.text_to_speech(response_text)

            duration = (datetime.now() - start_time).total_seconds()

            return {
                'text': text,
                'response': response_text,
                'audio_url': audio_response,
                'intent': 'unknown',  # TODO: Implementar detecção de intenção
                'timestamp': datetime.now().isoformat(),
                'duration_ms': int(duration * 1000)
            }

        except Exception as e:
            logger.error(f"Error processing audio: {e}", exc_info=True)
            return None

    async def _detect_voice_activity(self, audio_data: bytes) -> bool:
        """
        Detecta se há atividade de voz no áudio

        Args:
            audio_data: Dados de áudio

        Returns:
            True se detectou voz
        """
        if not self.vad:
            # Se não tiver VAD, assumir que tem voz
            return True

        try:
            # VAD funciona com frames de áudio
            # Aqui é uma implementação simplificada
            # Em produção, processar em chunks adequados
            return True  # TODO: Implementar VAD corretamente

        except Exception as e:
            logger.error(f"Error in VAD: {e}")
            return True

    async def speech_to_text(self, audio_data: bytes) -> Optional[str]:
        """
        Converte áudio em texto usando Whisper

        Args:
            audio_data: Dados de áudio

        Returns:
            Texto transcrito ou None
        """
        if not self.whisper_model:
            logger.warning("Whisper model not available")
            return None

        try:
            # Salvar áudio temporariamente
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_audio:
                temp_audio.write(audio_data)
                temp_audio_path = temp_audio.name

            # Transcrever
            result = self.whisper_model.transcribe(
                temp_audio_path,
                language=settings.WHISPER_LANGUAGE
            )

            text = result['text'].strip()

            # Limpar arquivo temporário
            import os
            os.unlink(temp_audio_path)

            return text if text else None

        except Exception as e:
            logger.error(f"Error in speech-to-text: {e}", exc_info=True)
            return None

    async def text_to_speech(self, text: str) -> Optional[str]:
        """
        Converte texto em áudio

        Args:
            text: Texto a ser convertido

        Returns:
            URL ou path do áudio gerado
        """
        if not self.tts_engine:
            logger.warning("TTS engine not available")
            return None

        try:
            if settings.TTS_ENGINE == "openai":
                response = await self.tts_engine.audio.speech.create(
                    model="tts-1",
                    voice="nova",  # TODO: Configurar voz em PT-BR
                    input=text,
                    speed=settings.TTS_SPEED
                )

                # Salvar áudio
                audio_path = f"{settings.AUDIO_TEMP_DIR}/response_{datetime.now().timestamp()}.mp3"
                response.stream_to_file(audio_path)

                return audio_path

            elif settings.TTS_ENGINE == "google":
                from google.cloud import texttospeech

                synthesis_input = texttospeech.SynthesisInput(text=text)

                voice = texttospeech.VoiceSelectionParams(
                    language_code="pt-BR",
                    name=settings.TTS_VOICE
                )

                audio_config = texttospeech.AudioConfig(
                    audio_encoding=texttospeech.AudioEncoding.MP3,
                    speaking_rate=settings.TTS_SPEED,
                    pitch=settings.TTS_PITCH
                )

                response = self.tts_engine.synthesize_speech(
                    input=synthesis_input,
                    voice=voice,
                    audio_config=audio_config
                )

                # Salvar áudio
                audio_path = f"{settings.AUDIO_TEMP_DIR}/response_{datetime.now().timestamp()}.mp3"
                with open(audio_path, "wb") as out:
                    out.write(response.audio_content)

                return audio_path

        except Exception as e:
            logger.error(f"Error in text-to-speech: {e}", exc_info=True)
            return None

    def _check_wake_word(self, text: str) -> bool:
        """
        Verifica se o texto contém a wake word

        Args:
            text: Texto transcrito

        Returns:
            True se contém wake word
        """
        wake_word = settings.WAKE_WORD.lower()
        text_lower = text.lower()

        # Variações comuns da wake word
        variations = [
            wake_word,
            f"hey {wake_word}",
            f"oi {wake_word}",
            f"olá {wake_word}",
        ]

        return any(variation in text_lower for variation in variations)

    async def _process_command(self, text: str) -> str:
        """
        Processa comando de voz

        Args:
            text: Texto do comando

        Returns:
            Resposta em texto
        """
        # TODO: Integrar com sistema de NLU e processamento de intenções
        # Por enquanto, resposta simples

        text_lower = text.lower()

        # Comandos básicos
        if "como você está" in text_lower or "tudo bem" in text_lower:
            return "Estou bem, obrigada por perguntar! Como posso ajudar você hoje?"

        elif "que horas são" in text_lower or "que horas" in text_lower:
            now = datetime.now()
            return f"São {now.hour} horas e {now.minute} minutos."

        elif "bom dia" in text_lower:
            return "Bom dia! Como posso ajudar você hoje?"

        elif "boa tarde" in text_lower:
            return "Boa tarde! Em que posso ser útil?"

        elif "boa noite" in text_lower:
            return "Boa noite! Precisa de ajuda com algo?"

        else:
            return "Entendi. Como posso ajudar com isso?"
