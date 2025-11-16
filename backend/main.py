"""
IA Personal - Main Application Entry Point
"""
import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from core.config import settings
from core.state_manager import StateManager
from core.monitor import SelfMonitor
from api.routes import api_router
from services.voice.voice_engine import VoiceEngine
from services.proactive.proactive_engine import ProactiveEngine
from ml.learning.routine_learner import RoutineLearner

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Lifespan context manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    logger.info("Starting IA Personal Assistant...")

    # Initialize core components
    app.state.state_manager = StateManager()
    app.state.voice_engine = VoiceEngine()
    app.state.proactive_engine = ProactiveEngine()
    app.state.routine_learner = RoutineLearner()
    app.state.self_monitor = SelfMonitor()

    # Start background tasks
    asyncio.create_task(app.state.self_monitor.start_monitoring())
    asyncio.create_task(app.state.proactive_engine.start())

    logger.info("✓ All systems initialized")

    yield

    # Cleanup
    logger.info("Shutting down IA Personal Assistant...")
    await app.state.self_monitor.stop()
    await app.state.proactive_engine.stop()
    logger.info("✓ Shutdown complete")


# Create FastAPI application
app = FastAPI(
    title="IA Personal Assistant",
    description="Assistente pessoal inteligente com voz e aprendizado contínuo",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "IA Personal Assistant",
        "version": "1.0.0",
        "status": "online",
        "state": app.state.state_manager.current_state.value
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    health_status = await app.state.self_monitor.get_health_status()
    return JSONResponse(
        status_code=200 if health_status["status"] == "healthy" else 503,
        content=health_status
    )


@app.websocket("/ws/voice")
async def websocket_voice_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time voice communication"""
    await websocket.accept()
    logger.info(f"WebSocket connection established: {websocket.client}")

    try:
        # Set state to listening
        app.state.state_manager.set_state("listening")

        while True:
            # Receive audio data
            data = await websocket.receive_bytes()

            # Process audio with voice engine
            result = await app.state.voice_engine.process_audio(data)

            if result:
                # Send response back
                await websocket.send_json({
                    "type": "response",
                    "text": result.get("text"),
                    "audio": result.get("audio_url"),
                    "intent": result.get("intent"),
                    "timestamp": result.get("timestamp")
                })

    except WebSocketDisconnect:
        logger.info(f"WebSocket disconnected: {websocket.client}")
    except Exception as e:
        logger.error(f"WebSocket error: {e}", exc_info=True)
        await websocket.close()


@app.websocket("/ws/status")
async def websocket_status_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time status updates"""
    await websocket.accept()

    try:
        while True:
            # Send current status
            status = {
                "state": app.state.state_manager.current_state.value,
                "online": not app.state.state_manager.is_offline,
                "processing": app.state.state_manager.is_processing,
                "timestamp": asyncio.get_event_loop().time()
            }

            await websocket.send_json(status)
            await asyncio.sleep(settings.WS_HEARTBEAT_INTERVAL)

    except WebSocketDisconnect:
        logger.info("Status WebSocket disconnected")
    except Exception as e:
        logger.error(f"Status WebSocket error: {e}")
        await websocket.close()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
