"""
State Manager - Gerencia os estados da IA (listening, muted, offline, processing)
"""
import asyncio
import logging
from enum import Enum
from typing import Optional, Callable
from datetime import datetime


logger = logging.getLogger(__name__)


class AIState(Enum):
    """Estados possíveis da IA"""
    LISTENING = "listening"      # Escuta contínua ativa
    MUTED = "muted"             # Modo mudo
    OFFLINE = "offline"         # Sem conexão com internet
    PROCESSING = "processing"   # Processando comando
    IDLE = "idle"              # Ociosa


class StateManager:
    """Gerencia estados da IA e transições"""

    def __init__(self):
        self._current_state = AIState.IDLE
        self._previous_state: Optional[AIState] = None
        self._state_change_callbacks: list[Callable] = []
        self._state_history: list[tuple[AIState, datetime]] = []
        self._lock = asyncio.Lock()

        logger.info("StateManager initialized")

    @property
    def current_state(self) -> AIState:
        """Retorna o estado atual"""
        return self._current_state

    @property
    def is_listening(self) -> bool:
        """Verifica se está em modo de escuta"""
        return self._current_state == AIState.LISTENING

    @property
    def is_muted(self) -> bool:
        """Verifica se está em modo mudo"""
        return self._current_state == AIState.MUTED

    @property
    def is_offline(self) -> bool:
        """Verifica se está em modo offline"""
        return self._current_state == AIState.OFFLINE

    @property
    def is_processing(self) -> bool:
        """Verifica se está processando"""
        return self._current_state == AIState.PROCESSING

    async def set_state(self, new_state: str | AIState) -> bool:
        """
        Define novo estado

        Args:
            new_state: Novo estado (string ou AIState)

        Returns:
            True se a transição foi bem-sucedida
        """
        async with self._lock:
            # Converter string para enum se necessário
            if isinstance(new_state, str):
                try:
                    new_state = AIState(new_state)
                except ValueError:
                    logger.error(f"Invalid state: {new_state}")
                    return False

            # Verificar se é uma transição válida
            if not self._is_valid_transition(self._current_state, new_state):
                logger.warning(
                    f"Invalid state transition: {self._current_state.value} -> {new_state.value}"
                )
                return False

            # Salvar estado anterior
            self._previous_state = self._current_state
            self._current_state = new_state

            # Adicionar ao histórico
            self._state_history.append((new_state, datetime.now()))

            # Limitar histórico a últimas 100 entradas
            if len(self._state_history) > 100:
                self._state_history = self._state_history[-100:]

            logger.info(f"State changed: {self._previous_state.value} -> {new_state.value}")

            # Notificar callbacks
            await self._notify_state_change(self._previous_state, new_state)

            return True

    def _is_valid_transition(self, from_state: AIState, to_state: AIState) -> bool:
        """
        Verifica se a transição de estado é válida

        Args:
            from_state: Estado atual
            to_state: Novo estado

        Returns:
            True se a transição é válida
        """
        # Todas as transições são válidas exceto algumas específicas
        # Por exemplo, não pode ir direto de OFFLINE para LISTENING sem passar por IDLE

        if from_state == AIState.OFFLINE and to_state == AIState.LISTENING:
            # Precisa voltar online primeiro
            return False

        return True

    async def _notify_state_change(self, old_state: AIState, new_state: AIState):
        """Notifica callbacks sobre mudança de estado"""
        for callback in self._state_change_callbacks:
            try:
                if asyncio.iscoroutinefunction(callback):
                    await callback(old_state, new_state)
                else:
                    callback(old_state, new_state)
            except Exception as e:
                logger.error(f"Error in state change callback: {e}", exc_info=True)

    def register_callback(self, callback: Callable):
        """
        Registra callback para ser chamado em mudanças de estado

        Args:
            callback: Função a ser chamada (pode ser async)
        """
        self._state_change_callbacks.append(callback)
        logger.debug(f"Registered state change callback: {callback.__name__}")

    def get_state_history(self, limit: int = 10) -> list[dict]:
        """
        Retorna histórico de estados

        Args:
            limit: Número máximo de entradas

        Returns:
            Lista com histórico de estados
        """
        return [
            {
                "state": state.value,
                "timestamp": timestamp.isoformat()
            }
            for state, timestamp in self._state_history[-limit:]
        ]

    async def enter_listening_mode(self):
        """Entra em modo de escuta contínua"""
        await self.set_state(AIState.LISTENING)
        logger.info("Entered listening mode")

    async def enter_muted_mode(self):
        """Entra em modo mudo"""
        await self.set_state(AIState.MUTED)
        logger.info("Entered muted mode")

    async def enter_offline_mode(self):
        """Entra em modo offline"""
        await self.set_state(AIState.OFFLINE)
        logger.info("Entered offline mode - limited functionality")

    async def resume_from_muted(self):
        """Retorna do modo mudo para o estado anterior ou listening"""
        if self._previous_state and self._previous_state != AIState.MUTED:
            await self.set_state(self._previous_state)
        else:
            await self.set_state(AIState.LISTENING)
        logger.info("Resumed from muted mode")

    async def check_online_status(self) -> bool:
        """
        Verifica se há conexão com internet

        Returns:
            True se online
        """
        try:
            # Tentar fazer uma requisição simples
            import httpx
            async with httpx.AsyncClient() as client:
                response = await client.get("https://www.google.com", timeout=5.0)
                is_online = response.status_code == 200

                if is_online and self._current_state == AIState.OFFLINE:
                    # Voltou online
                    await self.set_state(AIState.IDLE)
                    logger.info("Connection restored - back online")
                elif not is_online and self._current_state != AIState.OFFLINE:
                    # Ficou offline
                    await self.enter_offline_mode()

                return is_online
        except Exception as e:
            logger.debug(f"Online check failed: {e}")
            if self._current_state != AIState.OFFLINE:
                await self.enter_offline_mode()
            return False
