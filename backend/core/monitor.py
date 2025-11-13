"""
Self-Monitor - Auto-monitoramento e análise de performance
A IA monitora sua própria performance e identifica possíveis melhorias
"""
import asyncio
import logging
import psutil
import time
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from collections import deque

from core.config import settings


logger = logging.getLogger(__name__)


class SelfMonitor:
    """Sistema de auto-monitoramento da IA"""

    def __init__(self):
        self.is_running = False
        self.metrics_history = deque(maxlen=1000)
        self.error_log = deque(maxlen=100)
        self.performance_issues = []
        self.improvement_suggestions = []

        # Métricas
        self.response_times = deque(maxlen=100)
        self.memory_usage = deque(maxlen=100)
        self.cpu_usage = deque(maxlen=100)

        logger.info("SelfMonitor initialized")

    async def start_monitoring(self):
        """Inicia o monitoramento contínuo"""
        if not settings.ENABLE_SELF_MONITORING:
            logger.info("Self-monitoring is disabled")
            return

        self.is_running = True
        logger.info("Starting self-monitoring...")

        # Iniciar tarefas de monitoramento
        asyncio.create_task(self._monitor_performance())
        asyncio.create_task(self._monitor_health())
        asyncio.create_task(self._analyze_and_suggest_improvements())

    async def stop(self):
        """Para o monitoramento"""
        self.is_running = False
        logger.info("Self-monitoring stopped")

    async def _monitor_performance(self):
        """Monitora performance do sistema"""
        while self.is_running:
            try:
                # CPU usage
                cpu_percent = psutil.cpu_percent(interval=1)
                self.cpu_usage.append({
                    'value': cpu_percent,
                    'timestamp': datetime.now()
                })

                # Memory usage
                memory = psutil.virtual_memory()
                self.memory_usage.append({
                    'value': memory.percent,
                    'timestamp': datetime.now()
                })

                # Verificar se há problemas de performance
                if cpu_percent > 80:
                    await self._log_issue("HIGH_CPU", f"CPU usage is high: {cpu_percent}%")

                if memory.percent > 80:
                    await self._log_issue("HIGH_MEMORY", f"Memory usage is high: {memory.percent}%")

                await asyncio.sleep(settings.PERFORMANCE_CHECK_INTERVAL)

            except Exception as e:
                logger.error(f"Error monitoring performance: {e}", exc_info=True)
                await asyncio.sleep(60)

    async def _monitor_health(self):
        """Monitora saúde geral do sistema"""
        while self.is_running:
            try:
                health_status = await self.get_health_status()

                # Log se houver problemas
                if health_status['status'] != 'healthy':
                    logger.warning(f"Health check warning: {health_status}")

                await asyncio.sleep(settings.HEALTH_CHECK_INTERVAL)

            except Exception as e:
                logger.error(f"Error in health check: {e}", exc_info=True)
                await asyncio.sleep(60)

    async def _analyze_and_suggest_improvements(self):
        """Analisa o código e sugere melhorias"""
        if not settings.AUTO_IMPROVEMENT_ENABLED:
            return

        while self.is_running:
            try:
                # Analisar métricas coletadas
                avg_response_time = self._calculate_avg_response_time()
                avg_cpu = self._calculate_avg_cpu()
                avg_memory = self._calculate_avg_memory()

                # Sugerir melhorias baseadas nas métricas
                if avg_response_time > 2.0:  # 2 segundos
                    await self._suggest_improvement(
                        "SLOW_RESPONSE",
                        "Average response time is high. Consider:\n"
                        "1. Implementing caching for frequent queries\n"
                        "2. Optimizing database queries\n"
                        "3. Using async operations where possible",
                        priority=8
                    )

                if avg_memory > 70:
                    await self._suggest_improvement(
                        "HIGH_MEMORY",
                        "Memory usage is consistently high. Consider:\n"
                        "1. Implementing proper cleanup of old data\n"
                        "2. Using generators for large datasets\n"
                        "3. Reviewing memory leaks",
                        priority=7
                    )

                # Analisar padrões de erro
                await self._analyze_error_patterns()

                # Esperar antes da próxima análise
                await asyncio.sleep(settings.LEARNING_UPDATE_INTERVAL)

            except Exception as e:
                logger.error(f"Error analyzing improvements: {e}", exc_info=True)
                await asyncio.sleep(300)

    async def _analyze_error_patterns(self):
        """Analisa padrões de erros e sugere correções"""
        if len(self.error_log) < 10:
            return

        # Contar tipos de erros
        error_types = {}
        for error in self.error_log:
            error_type = error.get('type', 'UNKNOWN')
            error_types[error_type] = error_types.get(error_type, 0) + 1

        # Identificar erros recorrentes
        for error_type, count in error_types.items():
            if count > 5:  # Mais de 5 ocorrências
                await self._suggest_improvement(
                    f"RECURRING_ERROR_{error_type}",
                    f"Detected recurring error: {error_type} (occurred {count} times)\n"
                    f"Suggested actions:\n"
                    f"1. Review error handling for {error_type}\n"
                    f"2. Add specific error recovery logic\n"
                    f"3. Implement retry mechanism if applicable",
                    priority=9
                )

    async def _log_issue(self, issue_type: str, message: str):
        """Registra um problema identificado"""
        issue = {
            'type': issue_type,
            'message': message,
            'timestamp': datetime.now(),
        }
        self.performance_issues.append(issue)
        logger.warning(f"Performance issue detected: {issue_type} - {message}")

    async def _suggest_improvement(self, suggestion_type: str, description: str, priority: int = 5):
        """Adiciona uma sugestão de melhoria"""
        # Verificar se já existe sugestão similar
        for suggestion in self.improvement_suggestions:
            if suggestion['type'] == suggestion_type:
                # Atualizar timestamp da sugestão existente
                suggestion['last_suggested'] = datetime.now()
                return

        suggestion = {
            'type': suggestion_type,
            'description': description,
            'priority': priority,
            'created_at': datetime.now(),
            'last_suggested': datetime.now(),
            'status': 'pending'
        }

        self.improvement_suggestions.append(suggestion)
        logger.info(f"New improvement suggestion: {suggestion_type} (priority: {priority})")

        # Se for alta prioridade, também logar como warning
        if priority >= 8:
            logger.warning(f"HIGH PRIORITY improvement needed: {description}")

    def _calculate_avg_response_time(self) -> float:
        """Calcula tempo médio de resposta"""
        if not self.response_times:
            return 0.0

        return sum(rt['value'] for rt in self.response_times) / len(self.response_times)

    def _calculate_avg_cpu(self) -> float:
        """Calcula uso médio de CPU"""
        if not self.cpu_usage:
            return 0.0

        return sum(cpu['value'] for cpu in self.cpu_usage) / len(self.cpu_usage)

    def _calculate_avg_memory(self) -> float:
        """Calcula uso médio de memória"""
        if not self.memory_usage:
            return 0.0

        return sum(mem['value'] for mem in self.memory_usage) / len(self.memory_usage)

    async def get_health_status(self) -> Dict:
        """
        Retorna status de saúde do sistema

        Returns:
            Dict com informações de saúde
        """
        try:
            cpu_avg = self._calculate_avg_cpu()
            memory_avg = self._calculate_avg_memory()
            response_time_avg = self._calculate_avg_response_time()

            # Determinar status geral
            status = "healthy"
            issues = []

            if cpu_avg > 80:
                status = "warning"
                issues.append("High CPU usage")

            if memory_avg > 80:
                status = "warning"
                issues.append("High memory usage")

            if response_time_avg > 3.0:
                status = "warning"
                issues.append("Slow response time")

            if len(self.performance_issues) > 10:
                status = "degraded"
                issues.append("Multiple performance issues")

            return {
                "status": status,
                "timestamp": datetime.now().isoformat(),
                "metrics": {
                    "cpu_avg": round(cpu_avg, 2),
                    "memory_avg": round(memory_avg, 2),
                    "response_time_avg": round(response_time_avg, 2),
                },
                "issues": issues,
                "pending_improvements": len([s for s in self.improvement_suggestions if s['status'] == 'pending'])
            }

        except Exception as e:
            logger.error(f"Error getting health status: {e}")
            return {
                "status": "error",
                "message": str(e)
            }

    def get_improvement_suggestions(self, min_priority: int = 0) -> List[Dict]:
        """
        Retorna sugestões de melhoria

        Args:
            min_priority: Prioridade mínima (0-10)

        Returns:
            Lista de sugestões
        """
        return sorted(
            [s for s in self.improvement_suggestions if s['priority'] >= min_priority and s['status'] == 'pending'],
            key=lambda x: x['priority'],
            reverse=True
        )

    async def record_response_time(self, duration: float):
        """Registra tempo de resposta de uma operação"""
        self.response_times.append({
            'value': duration,
            'timestamp': datetime.now()
        })

    async def record_error(self, error_type: str, error_message: str, metadata: Optional[Dict] = None):
        """Registra um erro ocorrido"""
        error = {
            'type': error_type,
            'message': error_message,
            'metadata': metadata or {},
            'timestamp': datetime.now()
        }
        self.error_log.append(error)
        logger.error(f"Error recorded: {error_type} - {error_message}")
