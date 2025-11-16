"""
Office365 Client - Integração com Office365 (Calendar, Email, Copilot)
"""
import logging
from typing import Optional, List, Dict
from datetime import datetime, timedelta

from core.config import settings


logger = logging.getLogger(__name__)


class Office365Client:
    """Cliente para integração com Office365"""

    def __init__(self):
        self.account = None

        if all([settings.O365_CLIENT_ID, settings.O365_CLIENT_SECRET]):
            try:
                from O365 import Account

                credentials = (settings.O365_CLIENT_ID, settings.O365_CLIENT_SECRET)
                self.account = Account(credentials)

                # TODO: Implementar autenticação OAuth
                # Por enquanto, apenas inicializar
                logger.info("Office365 client initialized")

            except Exception as e:
                logger.error(f"Error initializing Office365: {e}")
        else:
            logger.warning("Office365 credentials not configured")

    async def get_calendar_events(
        self,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[Dict]:
        """
        Obtém eventos do calendário

        Args:
            start_date: Data inicial
            end_date: Data final

        Returns:
            Lista de eventos
        """
        if not self.account:
            return []

        try:
            # Definir período padrão (hoje)
            if not start_date:
                start_date = datetime.now().replace(hour=0, minute=0, second=0)
            if not end_date:
                end_date = start_date + timedelta(days=1)

            schedule = self.account.schedule()
            calendar = schedule.get_default_calendar()

            query = calendar.new_query('start').greater_equal(start_date)
            query.chain('and').on_attribute('end').less_equal(end_date)

            events = calendar.get_events(query=query, include_recurring=True)

            return [
                {
                    'id': event.object_id,
                    'title': event.subject,
                    'start_time': event.start,
                    'end_time': event.end,
                    'location': event.location.get('displayName', ''),
                    'organizer': event.organizer,
                    'attendees': [a.address for a in event.attendees],
                }
                for event in events
            ]

        except Exception as e:
            logger.error(f"Error getting calendar events: {e}", exc_info=True)
            return []

    async def create_calendar_event(
        self,
        title: str,
        start_time: datetime,
        end_time: datetime,
        location: Optional[str] = None,
        description: Optional[str] = None
    ) -> Optional[str]:
        """
        Cria evento no calendário

        Args:
            title: Título do evento
            start_time: Hora de início
            end_time: Hora de término
            location: Local
            description: Descrição

        Returns:
            ID do evento criado ou None
        """
        if not self.account:
            return None

        try:
            schedule = self.account.schedule()
            calendar = schedule.get_default_calendar()

            event = calendar.new_event()
            event.subject = title
            event.start = start_time
            event.end = end_time

            if location:
                event.location = location

            if description:
                event.body = description

            event.save()

            logger.info(f"Calendar event created: {title}")
            return event.object_id

        except Exception as e:
            logger.error(f"Error creating calendar event: {e}", exc_info=True)
            return None

    async def send_email(
        self,
        to: List[str],
        subject: str,
        body: str,
        cc: Optional[List[str]] = None
    ) -> bool:
        """
        Envia email

        Args:
            to: Destinatários
            subject: Assunto
            body: Corpo do email
            cc: Cópia

        Returns:
            True se enviado com sucesso
        """
        if not self.account:
            return False

        try:
            mailbox = self.account.mailbox()
            message = mailbox.new_message()

            message.to.add(to)
            if cc:
                message.cc.add(cc)

            message.subject = subject
            message.body = body

            message.send()

            logger.info(f"Email sent to {', '.join(to)}")
            return True

        except Exception as e:
            logger.error(f"Error sending email: {e}", exc_info=True)
            return False
