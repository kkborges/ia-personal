"""
API Routes - Endpoints REST da aplicação
"""
from fastapi import APIRouter, HTTPException, Depends, Request
from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel


# Schemas
class VoiceCommandRequest(BaseModel):
    text: str
    audio_url: Optional[str] = None


class VoiceCommandResponse(BaseModel):
    response: str
    intent: Optional[str] = None
    audio_url: Optional[str] = None


class RoutineResponse(BaseModel):
    id: int
    description: str
    pattern: dict
    confidence: float
    occurrences: int


class SuggestionResponse(BaseModel):
    message: str
    priority: int
    type: str


class HealthResponse(BaseModel):
    status: str
    timestamp: str
    metrics: dict
    issues: List[str]


class StateChangeRequest(BaseModel):
    state: str  # listening, muted, offline, processing, idle


# Router
api_router = APIRouter()


@api_router.get("/status")
async def get_status(request: Request):
    """Retorna status atual da IA"""
    state_manager = request.app.state.state_manager

    return {
        "status": "online",
        "state": state_manager.current_state.value,
        "is_listening": state_manager.is_listening,
        "is_muted": state_manager.is_muted,
        "is_offline": state_manager.is_offline,
        "timestamp": datetime.now().isoformat()
    }


@api_router.post("/state")
async def change_state(state_request: StateChangeRequest, request: Request):
    """Muda o estado da IA"""
    state_manager = request.app.state.state_manager

    success = await state_manager.set_state(state_request.state)

    if not success:
        raise HTTPException(status_code=400, detail="Invalid state transition")

    return {
        "success": True,
        "new_state": state_manager.current_state.value
    }


@api_router.get("/state/history")
async def get_state_history(request: Request, limit: int = 10):
    """Retorna histórico de estados"""
    state_manager = request.app.state.state_manager

    return {
        "history": state_manager.get_state_history(limit=limit)
    }


@api_router.post("/voice/command", response_model=VoiceCommandResponse)
async def process_voice_command(command: VoiceCommandRequest, request: Request):
    """Processa comando de voz em texto"""
    # TODO: Processar comando e gerar resposta
    # Integrar com NLU e demais serviços

    return VoiceCommandResponse(
        response="Comando recebido e processado",
        intent="unknown",
        audio_url=None
    )


@api_router.get("/routines", response_model=List[RoutineResponse])
async def get_learned_routines(request: Request, min_confidence: float = 0.7):
    """Retorna rotinas aprendidas"""
    routine_learner = request.app.state.routine_learner

    routines = routine_learner.get_active_routines(min_confidence=min_confidence)

    return [
        RoutineResponse(
            id=r['id'],
            description=r['description'],
            pattern=r['pattern'],
            confidence=r['confidence'],
            occurrences=r['occurrences']
        )
        for r in routines
    ]


@api_router.get("/suggestions", response_model=List[SuggestionResponse])
async def get_pending_suggestions(request: Request):
    """Retorna sugestões pendentes"""
    proactive_engine = request.app.state.proactive_engine

    conversations = proactive_engine.get_pending_conversations()

    return [
        SuggestionResponse(
            message=c['message'],
            priority=c['priority'],
            type='proactive'
        )
        for c in conversations
    ]


@api_router.get("/health", response_model=HealthResponse)
async def get_health(request: Request):
    """Retorna status de saúde do sistema"""
    self_monitor = request.app.state.self_monitor

    health = await self_monitor.get_health_status()

    return HealthResponse(**health)


@api_router.get("/improvements")
async def get_improvement_suggestions(request: Request, min_priority: int = 5):
    """Retorna sugestões de melhoria do auto-monitoramento"""
    self_monitor = request.app.state.self_monitor

    suggestions = self_monitor.get_improvement_suggestions(min_priority=min_priority)

    return {
        "suggestions": suggestions
    }


@api_router.post("/event/record")
async def record_event(event_type: str, data: dict, request: Request):
    """Registra um evento para aprendizado de rotinas"""
    routine_learner = request.app.state.routine_learner

    await routine_learner.record_event(event_type, data)

    return {
        "success": True,
        "message": "Event recorded"
    }


@api_router.get("/calendar/today")
async def get_today_calendar(request: Request):
    """Retorna eventos do calendário de hoje"""
    # TODO: Integrar com Office365/Google Calendar
    return {
        "events": []
    }


@api_router.post("/proactive/greeting")
async def send_greeting(request: Request):
    """Força envio de saudação"""
    proactive_engine = request.app.state.proactive_engine

    await proactive_engine._send_morning_greeting()

    return {
        "success": True,
        "message": "Greeting sent"
    }
