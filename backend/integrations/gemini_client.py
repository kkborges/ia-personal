"""
Google Gemini Client - Integração com Google Gemini
"""
import logging
from typing import Optional, List, Dict

from core.config import settings


logger = logging.getLogger(__name__)


class GeminiClient:
    """Cliente para integração com Google Gemini"""

    def __init__(self):
        self.client = None
        if settings.GOOGLE_AI_API_KEY:
            try:
                import google.generativeai as genai
                genai.configure(api_key=settings.GOOGLE_AI_API_KEY)
                self.model = genai.GenerativeModel('gemini-pro')
                logger.info("Gemini client initialized")
            except Exception as e:
                logger.error(f"Error initializing Gemini: {e}")
        else:
            logger.warning("Google AI API key not configured")

    async def chat(self, message: str, context: Optional[List[Dict]] = None) -> Optional[str]:
        """
        Envia mensagem para Gemini

        Args:
            message: Mensagem do usuário
            context: Contexto da conversa

        Returns:
            Resposta do Gemini ou None
        """
        if not self.model:
            logger.error("Gemini model not available")
            return None

        try:
            # TODO: Implementar histórico de conversa
            response = self.model.generate_content(message)
            return response.text

        except Exception as e:
            logger.error(f"Error calling Gemini API: {e}", exc_info=True)
            return None

    async def generate_summary(self, text: str) -> Optional[str]:
        """
        Gera resumo de um texto

        Args:
            text: Texto a resumir

        Returns:
            Resumo ou None
        """
        if not self.model:
            return None

        try:
            prompt = f"Resuma o seguinte texto em português:\n\n{text}"
            response = await self.chat(prompt)
            return response

        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return None
