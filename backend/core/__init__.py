"""
Core module - Central components of the application
"""
from .config import settings
from .state_manager import StateManager, AIState
from .monitor import SelfMonitor

__all__ = ['settings', 'StateManager', 'AIState', 'SelfMonitor']
