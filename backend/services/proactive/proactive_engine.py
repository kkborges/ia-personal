"""
Proactive Engine - Motor de sugestões e ações proativas
Responsável por iniciar conversas, fazer sugestões e gerenciar agenda
"""
import asyncio
import logging
from typing import Optional, Dict, List
from datetime import datetime, timedelta
import random

from core.config import settings


logger = logging.getLogger(__name__)


class ProactiveEngine:
    """Engine para ações proativas da IA"""

    def __init__(self):
        self.is_running = False
        self.last_greeting_time = None
        self.active_suggestions = []
        self.conversation_queue = []

        logger.info("ProactiveEngine initialized")

    async def start(self):
        """Inicia o engine proativo"""
        if not settings.ENABLE_PROACTIVE_SUGGESTIONS:
            logger.info("Proactive suggestions are disabled")
            return

        self.is_running = True
        logger.info("Starting proactive engine...")

        # Iniciar tarefas proativas
        asyncio.create_task(self._morning_greeting_routine())
        asyncio.create_task(self._context_analysis_routine())
        asyncio.create_task(self._calendar_reminder_routine())

    async def stop(self):
        """Para o engine proativo"""
        self.is_running = False
        logger.info("Proactive engine stopped")

    async def _morning_greeting_routine(self):
        """Rotina de saudação matinal"""
        while self.is_running:
            try:
                now = datetime.now()
                greeting_time = datetime.strptime(settings.MORNING_GREETING_TIME, "%H:%M").time()

                # Verificar se é hora de dar bom dia
                if (now.time().hour == greeting_time.hour and
                    now.time().minute == greeting_time.minute and
                    (not self.last_greeting_time or
                     self.last_greeting_time.date() < now.date())):

                    await self._send_morning_greeting()
                    self.last_greeting_time = now

                # Verificar a cada minuto
                await asyncio.sleep(60)

            except Exception as e:
                logger.error(f"Error in morning greeting routine: {e}", exc_info=True)
                await asyncio.sleep(300)

    async def _send_morning_greeting(self):
        """Envia saudação matinal"""
        greetings = [
            "Bom dia, Kleber! Como você está hoje?",
            "Bom dia! Pronto para começar o dia?",
            "Olá, Kleber! Bom dia! Posso ajudar com algo hoje?",
            "Bom dia! Espero que tenha dormido bem. Como posso ajudar hoje?",
        ]

        greeting = random.choice(greetings)

        # Adicionar informações contextuais
        context_info = await self._get_morning_context_info()
        if context_info:
            greeting += f"\n\n{context_info}"

        await self._queue_conversation(greeting, priority=8)
        logger.info("Morning greeting sent")

    async def _get_morning_context_info(self) -> Optional[str]:
        """
        Obtém informações contextuais para a saudação matinal

        Returns:
            Informações contextuais ou None
        """
        info_parts = []

        # TODO: Integrar com serviço de clima
        # weather = await self.get_weather()
        # if weather:
        #     info_parts.append(f"A previsão para hoje é de {weather['description']},
        #                        com temperatura de {weather['temp']}°C.")

        # TODO: Integrar com calendário
        # events = await self.get_today_events()
        # if events:
        #     info_parts.append(f"Você tem {len(events)} compromisso(s) agendado(s) para hoje.")

        # TODO: Integrar com notícias
        # news = await self.get_relevant_news()
        # if news:
        #     info_parts.append(f"Notícia importante: {news[0]['title']}")

        return "\n".join(info_parts) if info_parts else None

    async def _context_analysis_routine(self):
        """Rotina de análise de contexto para sugestões"""
        while self.is_running:
            try:
                # Analisar contexto atual
                suggestions = await self._analyze_current_context()

                # Processar sugestões
                for suggestion in suggestions:
                    await self._process_suggestion(suggestion)

                await asyncio.sleep(settings.CONTEXT_ANALYSIS_INTERVAL)

            except Exception as e:
                logger.error(f"Error in context analysis: {e}", exc_info=True)
                await asyncio.sleep(300)

    async def _analyze_current_context(self) -> List[Dict]:
        """
        Analisa contexto atual e gera sugestões

        Returns:
            Lista de sugestões
        """
        suggestions = []
        now = datetime.now()

        # TODO: Integrar com RoutineLearner
        # Verificar se há rotinas previstas para agora
        # routines = await routine_learner.get_predictions_for_time(now)
        # for routine in routines:
        #     suggestion = await routine_learner.suggest_for_routine(routine)
        #     if suggestion:
        #         suggestions.append({
        #             'type': 'routine',
        #             'message': suggestion,
        #             'priority': 7,
        #             'routine_id': routine['id']
        #         })

        # Verificar trânsito para rotinas conhecidas
        # TODO: Implementar análise de trânsito

        # Verificar lembretes de calendário
        # TODO: Implementar verificação de calendário

        return suggestions

    async def _calendar_reminder_routine(self):
        """Rotina de lembretes de calendário"""
        while self.is_running:
            try:
                # Verificar eventos próximos
                upcoming_events = await self._get_upcoming_events()

                for event in upcoming_events:
                    await self._send_event_reminder(event)

                # Verificar a cada 5 minutos
                await asyncio.sleep(300)

            except Exception as e:
                logger.error(f"Error in calendar reminder: {e}", exc_info=True)
                await asyncio.sleep(300)

    async def _get_upcoming_events(self) -> List[Dict]:
        """
        Obtém eventos próximos do calendário

        Returns:
            Lista de eventos
        """
        # TODO: Integrar com Office365 Calendar / Google Calendar
        # Por enquanto, retorna vazio
        return []

    async def _send_event_reminder(self, event: Dict):
        """
        Envia lembrete de evento

        Args:
            event: Dados do evento
        """
        event_time = event.get('start_time')
        reminder_minutes = event.get('reminder_minutes', 60)
        now = datetime.now()

        # Calcular tempo até o evento
        time_until_event = (event_time - now).total_seconds() / 60

        # Verificar se é hora de lembrar
        if abs(time_until_event - reminder_minutes) < 2:  # Margem de 2 minutos
            message = (
                f"Lembrete: Você tem '{event['title']}' "
                f"em {int(time_until_event)} minutos"
            )

            if event.get('location'):
                message += f", no local: {event['location']}"

            await self._queue_conversation(message, priority=9)
            logger.info(f"Event reminder sent: {event['title']}")

    async def _process_suggestion(self, suggestion: Dict):
        """
        Processa uma sugestão gerada

        Args:
            suggestion: Dados da sugestão
        """
        # Verificar se já foi enviada recentemente
        for active in self.active_suggestions:
            if (active['type'] == suggestion['type'] and
                active.get('routine_id') == suggestion.get('routine_id')):
                # Já foi enviada
                return

        # Adicionar às sugestões ativas
        self.active_suggestions.append({
            **suggestion,
            'sent_at': datetime.now()
        })

        # Limpar sugestões antigas (mais de 1 hora)
        self.active_suggestions = [
            s for s in self.active_suggestions
            if (datetime.now() - s['sent_at']).seconds < 3600
        ]

        # Enviar sugestão
        await self._queue_conversation(
            suggestion['message'],
            priority=suggestion.get('priority', 5)
        )

        logger.info(f"Suggestion sent: {suggestion['type']}")

    async def _queue_conversation(self, message: str, priority: int = 5):
        """
        Adiciona mensagem à fila de conversas

        Args:
            message: Mensagem a ser enviada
            priority: Prioridade (0-10)
        """
        conversation = {
            'message': message,
            'priority': priority,
            'queued_at': datetime.now(),
            'sent': False
        }

        self.conversation_queue.append(conversation)

        # Ordenar por prioridade
        self.conversation_queue.sort(key=lambda x: x['priority'], reverse=True)

        logger.debug(f"Conversation queued: {message[:50]}... (priority: {priority})")

        # TODO: Integrar com sistema de voz para enviar a mensagem
        # Por enquanto, apenas logar
        logger.info(f"🗣️ PROACTIVE MESSAGE: {message}")

    def get_pending_conversations(self) -> List[Dict]:
        """
        Retorna conversas pendentes

        Returns:
            Lista de conversas pendentes
        """
        return [c for c in self.conversation_queue if not c['sent']]

    async def mark_conversation_sent(self, conversation_index: int):
        """
        Marca conversa como enviada

        Args:
            conversation_index: Índice da conversa
        """
        if 0 <= conversation_index < len(self.conversation_queue):
            self.conversation_queue[conversation_index]['sent'] = True
            self.conversation_queue[conversation_index]['sent_at'] = datetime.now()

    async def suggest_music(self):
        """Sugere tocar música"""
        suggestions = [
            "Quer que eu peça para a Alexa tocar alguma música?",
            "Que tal ouvir uma música relaxante?",
            "Posso pedir para a Alexa tocar suas músicas favoritas, quer?",
        ]

        message = random.choice(suggestions)
        await self._queue_conversation(message, priority=3)

    async def check_traffic_for_routine(self, destination: str) -> Optional[str]:
        """
        Verifica trânsito para um destino

        Args:
            destination: Destino

        Returns:
            Informação de trânsito ou None
        """
        # TODO: Integrar com Google Maps API
        # Por enquanto, retorna exemplo
        return "O trânsito está 20% mais intenso que o normal."

    async def get_weather(self) -> Optional[Dict]:
        """
        Obtém previsão do tempo

        Returns:
            Dados do clima ou None
        """
        # TODO: Integrar com API de clima
        return None

    async def get_relevant_news(self, limit: int = 3) -> List[Dict]:
        """
        Obtém notícias relevantes

        Args:
            limit: Número de notícias

        Returns:
            Lista de notícias
        """
        # TODO: Integrar com API de notícias
        return []
