"""
Routine Learner - Sistema de aprendizado de rotinas
Detecta padrões e rotinas nas atividades do usuário
"""
import asyncio
import logging
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from collections import defaultdict
import json

from core.config import settings


logger = logging.getLogger(__name__)


class RoutineLearner:
    """Sistema de aprendizado de rotinas"""

    def __init__(self):
        self.patterns = defaultdict(list)
        self.detected_routines = []
        self.is_running = False

        logger.info("RoutineLearner initialized")

    async def start(self):
        """Inicia o aprendizado contínuo"""
        self.is_running = True
        logger.info("Starting routine learning...")

        # Tarefa periódica de análise
        asyncio.create_task(self._periodic_analysis())

    async def stop(self):
        """Para o aprendizado"""
        self.is_running = False
        logger.info("Routine learning stopped")

    async def record_event(self, event_type: str, data: Dict):
        """
        Registra um evento para análise de padrões

        Args:
            event_type: Tipo do evento (location, activity, conversation, etc)
            data: Dados do evento
        """
        event = {
            'type': event_type,
            'data': data,
            'timestamp': datetime.now(),
            'day_of_week': datetime.now().weekday(),
            'hour': datetime.now().hour,
            'minute': datetime.now().minute
        }

        self.patterns[event_type].append(event)

        # Limitar histórico
        if len(self.patterns[event_type]) > 1000:
            self.patterns[event_type] = self.patterns[event_type][-1000:]

        logger.debug(f"Event recorded: {event_type}")

        # Analisar se formou uma rotina
        await self._check_for_routine(event_type)

    async def _periodic_analysis(self):
        """Análise periódica de rotinas"""
        while self.is_running:
            try:
                logger.info("Running periodic routine analysis...")

                for event_type in self.patterns.keys():
                    await self._analyze_patterns(event_type)

                await asyncio.sleep(settings.LEARNING_UPDATE_INTERVAL)

            except Exception as e:
                logger.error(f"Error in periodic analysis: {e}", exc_info=True)
                await asyncio.sleep(300)

    async def _check_for_routine(self, event_type: str):
        """
        Verifica se um tipo de evento forma uma rotina

        Args:
            event_type: Tipo do evento
        """
        events = self.patterns[event_type]

        if len(events) < settings.ROUTINE_DETECTION_THRESHOLD:
            return

        # Analisar últimos N eventos
        recent_events = events[-settings.ROUTINE_DETECTION_THRESHOLD:]

        # Verificar se há padrão temporal
        pattern = self._detect_temporal_pattern(recent_events)

        if pattern:
            await self._create_routine(event_type, pattern, recent_events)

    def _detect_temporal_pattern(self, events: List[Dict]) -> Optional[Dict]:
        """
        Detecta padrões temporais em eventos

        Args:
            events: Lista de eventos

        Returns:
            Padrão detectado ou None
        """
        # Verificar padrão de dia da semana
        days = [e['day_of_week'] for e in events]
        hours = [e['hour'] for e in events]

        # Mesmo dia da semana?
        if len(set(days)) == 1:
            # Horário similar? (tolerância de 30 minutos)
            avg_hour = sum(hours) / len(hours)
            hour_variance = max(hours) - min(hours)

            if hour_variance <= 1:  # Dentro de 1 hora
                return {
                    'type': 'weekly',
                    'day_of_week': days[0],
                    'hour': int(avg_hour),
                    'confidence': min(0.9, len(events) / 10)
                }

        # Horário similar todo dia?
        avg_hour = sum(hours) / len(hours)
        hour_variance = max(hours) - min(hours)

        if hour_variance <= 1:
            return {
                'type': 'daily',
                'hour': int(avg_hour),
                'confidence': min(0.9, len(events) / 10)
            }

        return None

    async def _create_routine(self, event_type: str, pattern: Dict, events: List[Dict]):
        """
        Cria uma nova rotina detectada

        Args:
            event_type: Tipo do evento
            pattern: Padrão temporal
            events: Eventos que formaram a rotina
        """
        # Verificar se rotina já existe
        for routine in self.detected_routines:
            if (routine['event_type'] == event_type and
                routine['pattern']['type'] == pattern['type'] and
                routine['pattern'].get('day_of_week') == pattern.get('day_of_week')):
                # Rotina já existe, atualizar
                routine['occurrences'] += 1
                routine['confidence'] = min(0.99, routine['confidence'] + 0.05)
                routine['last_occurrence'] = datetime.now()
                logger.info(f"Updated existing routine: {routine['description']}")
                return

        # Criar nova rotina
        routine = {
            'id': len(self.detected_routines) + 1,
            'event_type': event_type,
            'pattern': pattern,
            'occurrences': len(events),
            'confidence': pattern['confidence'],
            'first_detected': datetime.now(),
            'last_occurrence': datetime.now(),
            'description': self._generate_routine_description(event_type, pattern),
            'events_sample': events[-3:],  # Últimos 3 eventos como amostra
            'is_active': True
        }

        self.detected_routines.append(routine)

        logger.info(f"✓ New routine detected: {routine['description']} (confidence: {pattern['confidence']:.2f})")

    def _generate_routine_description(self, event_type: str, pattern: Dict) -> str:
        """
        Gera descrição legível da rotina

        Args:
            event_type: Tipo do evento
            pattern: Padrão temporal

        Returns:
            Descrição da rotina
        """
        days_pt = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']

        if pattern['type'] == 'weekly':
            day_name = days_pt[pattern['day_of_week']]
            return f"{event_type} toda {day_name} às {pattern['hour']:02d}:00"

        elif pattern['type'] == 'daily':
            return f"{event_type} todos os dias às {pattern['hour']:02d}:00"

        return f"{event_type} regularmente"

    async def _analyze_patterns(self, event_type: str):
        """
        Análise profunda de padrões para um tipo de evento

        Args:
            event_type: Tipo do evento
        """
        events = self.patterns[event_type]

        if len(events) < 5:
            return

        # Análise de correlações
        # TODO: Implementar análise mais sofisticada com ML
        # Por exemplo, usar clustering para identificar grupos de eventos similares

        logger.debug(f"Analyzed {len(events)} events of type {event_type}")

    def get_active_routines(self, min_confidence: float = 0.7) -> List[Dict]:
        """
        Retorna rotinas ativas

        Args:
            min_confidence: Confiança mínima

        Returns:
            Lista de rotinas
        """
        return [
            r for r in self.detected_routines
            if r['is_active'] and r['confidence'] >= min_confidence
        ]

    async def get_predictions_for_time(self, target_time: datetime) -> List[Dict]:
        """
        Retorna predições de rotinas para um horário específico

        Args:
            target_time: Horário alvo

        Returns:
            Lista de rotinas que podem ocorrer
        """
        predictions = []

        for routine in self.get_active_routines():
            pattern = routine['pattern']

            # Verificar se o padrão se aplica ao horário alvo
            if pattern['type'] == 'weekly':
                if (target_time.weekday() == pattern['day_of_week'] and
                    abs(target_time.hour - pattern['hour']) <= 1):
                    predictions.append(routine)

            elif pattern['type'] == 'daily':
                if abs(target_time.hour - pattern['hour']) <= 1:
                    predictions.append(routine)

        return sorted(predictions, key=lambda x: x['confidence'], reverse=True)

    async def suggest_for_routine(self, routine: Dict) -> Optional[str]:
        """
        Gera sugestão baseada em uma rotina

        Args:
            routine: Rotina detectada

        Returns:
            Sugestão em texto ou None
        """
        # TODO: Integrar com outros sistemas (trânsito, clima, etc)
        # para gerar sugestões contextualizadas

        pattern = routine['pattern']
        event_type = routine['event_type']

        # Exemplo básico
        if 'natação' in event_type.lower() or 'swimming' in event_type.lower():
            return (
                f"Kleber, você costuma {event_type} neste horário. "
                "Não esqueça de levar as toalhas e os materiais das meninas!"
            )

        return None
