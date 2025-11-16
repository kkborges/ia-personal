"""
Custom decorators
"""
import time
import functools
from typing import Callable, Any
from utils.logger import get_logger

logger = get_logger(__name__)


def timeit(func: Callable) -> Callable:
    """
    Decorator para medir tempo de execução de funções

    Args:
        func: Função a decorar

    Returns:
        Função decorada
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()

        execution_time = end_time - start_time
        logger.info(f"{func.__name__} executed in {execution_time:.4f} seconds")

        return result
    return wrapper


def retry(max_attempts: int = 3, delay: float = 1.0, backoff: float = 2.0):
    """
    Decorator para retry automático com backoff exponencial

    Args:
        max_attempts: Número máximo de tentativas
        delay: Delay inicial entre tentativas (segundos)
        backoff: Multiplicador de backoff

    Returns:
        Decorator
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            last_exception = None

            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(
                        f"{func.__name__} attempt {attempt + 1}/{max_attempts} failed: {e}"
                    )

                    if attempt < max_attempts - 1:
                        time.sleep(current_delay)
                        current_delay *= backoff

            logger.error(f"{func.__name__} failed after {max_attempts} attempts")
            raise last_exception

        return wrapper
    return decorator


def cache_result(ttl: int = 3600):
    """
    Decorator para cache de resultados

    Args:
        ttl: Time to live em segundos

    Returns:
        Decorator
    """
    cache = {}

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            # Criar chave de cache
            key = f"{func.__name__}:{str(args)}:{str(kwargs)}"

            # Verificar se está no cache e não expirou
            if key in cache:
                result, timestamp = cache[key]
                if time.time() - timestamp < ttl:
                    logger.debug(f"Cache hit for {func.__name__}")
                    return result

            # Executar função e cachear resultado
            result = func(*args, **kwargs)
            cache[key] = (result, time.time())
            logger.debug(f"Cache miss for {func.__name__}, result cached")

            return result

        return wrapper
    return decorator


def async_timeit(func: Callable) -> Callable:
    """
    Decorator para medir tempo de execução de funções assíncronas

    Args:
        func: Função assíncrona a decorar

    Returns:
        Função decorada
    """
    @functools.wraps(func)
    async def wrapper(*args, **kwargs) -> Any:
        start_time = time.time()
        result = await func(*args, **kwargs)
        end_time = time.time()

        execution_time = end_time - start_time
        logger.info(f"{func.__name__} (async) executed in {execution_time:.4f} seconds")

        return result
    return wrapper


def log_exceptions(func: Callable) -> Callable:
    """
    Decorator para logar exceções automaticamente

    Args:
        func: Função a decorar

    Returns:
        Função decorada
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(f"Exception in {func.__name__}: {e}", exc_info=True)
            raise

    return wrapper
