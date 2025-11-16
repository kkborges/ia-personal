"""
Claude AI Client - Integração com Anthropic Claude
"""
import logging
from typing import Optional, List, Dict
from anthropic import AsyncAnthropic

from core.config import settings


logger = logging.getLogger(__name__)


class ClaudeClient:
    """Cliente para integração com Claude AI"""

    def __init__(self):
        self.client = None
        if settings.ANTHROPIC_API_KEY:
            self.client = AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)
            logger.info("Claude client initialized")
        else:
            logger.warning("Claude API key not configured")

    async def chat(
        self,
        message: str,
        context: Optional[List[Dict]] = None,
        max_tokens: int = 1024
    ) -> Optional[str]:
        """
        Envia mensagem para Claude

        Args:
            message: Mensagem do usuário
            context: Contexto da conversa (histórico)
            max_tokens: Número máximo de tokens na resposta

        Returns:
            Resposta do Claude ou None
        """
        if not self.client:
            logger.error("Claude client not available")
            return None

        try:
            messages = context or []
            messages.append({
                "role": "user",
                "content": message
            })

            response = await self.client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=max_tokens,
                messages=messages
            )

            return response.content[0].text

        except Exception as e:
            logger.error(f"Error calling Claude API: {e}", exc_info=True)
            return None

    async def analyze_intent(self, text: str) -> Optional[Dict]:
        """
        Analisa intenção de um texto usando Claude

        Args:
            text: Texto a analisar

        Returns:
            Intenção detectada ou None
        """
        if not self.client:
            return None

        try:
            prompt = f"""Analise a seguinte mensagem e identifique:
1. A intenção principal
2. Entidades mencionadas
3. Sentimento (positivo, neutro, negativo)
4. Se é uma pergunta, comando ou afirmação

Mensagem: {text}

Responda em formato JSON."""

            response = await self.chat(prompt, max_tokens=500)

            # TODO: Parsear resposta JSON
            return {"intent": "unknown", "raw_response": response}

        except Exception as e:
            logger.error(f"Error analyzing intent: {e}")
            return None
