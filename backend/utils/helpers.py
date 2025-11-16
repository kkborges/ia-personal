"""
General helper functions
"""
import os
import json
from pathlib import Path
from typing import Any, Dict, Optional, List
from datetime import datetime, timedelta
import asyncio


def ensure_dir(directory: str) -> Path:
    """
    Garante que diretório existe, cria se necessário

    Args:
        directory: Caminho do diretório

    Returns:
        Path object
    """
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path


def read_json_file(file_path: str) -> Optional[Dict[str, Any]]:
    """
    Lê arquivo JSON

    Args:
        file_path: Caminho do arquivo

    Returns:
        Dicionário ou None se erro
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def write_json_file(file_path: str, data: Dict[str, Any], indent: int = 2) -> bool:
    """
    Escreve dados em arquivo JSON

    Args:
        file_path: Caminho do arquivo
        data: Dados a escrever
        indent: Indentação

    Returns:
        True se sucesso, False se erro
    """
    try:
        ensure_dir(os.path.dirname(file_path))
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        return True
    except Exception:
        return False


def format_size(bytes: int) -> str:
    """
    Formata tamanho em bytes para formato legível

    Args:
        bytes: Tamanho em bytes

    Returns:
        String formatada (ex: "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.2f} PB"


def parse_duration(duration_str: str) -> timedelta:
    """
    Converte string de duração para timedelta

    Args:
        duration_str: String como "1h", "30m", "1d"

    Returns:
        timedelta object
    """
    units = {
        's': 'seconds',
        'm': 'minutes',
        'h': 'hours',
        'd': 'days',
        'w': 'weeks'
    }

    value = int(duration_str[:-1])
    unit = units.get(duration_str[-1], 'seconds')

    return timedelta(**{unit: value})


def format_datetime(dt: datetime, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Formata datetime para string

    Args:
        dt: Objeto datetime
        format: Formato desejado

    Returns:
        String formatada
    """
    return dt.strftime(format)


def get_time_of_day() -> str:
    """
    Retorna período do dia (manhã, tarde, noite)

    Returns:
        String com período do dia
    """
    hour = datetime.now().hour

    if 5 <= hour < 12:
        return "manhã"
    elif 12 <= hour < 18:
        return "tarde"
    else:
        return "noite"


def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
    """
    Divide lista em chunks menores

    Args:
        lst: Lista a dividir
        chunk_size: Tamanho de cada chunk

    Returns:
        Lista de chunks
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """
    Achata dicionário aninhado

    Args:
        d: Dicionário a achatar
        parent_key: Chave pai (para recursão)
        sep: Separador

    Returns:
        Dicionário achatado
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


async def run_async_tasks(tasks: List[Any], max_concurrent: int = 10) -> List[Any]:
    """
    Executa tarefas assíncronas com limite de concorrência

    Args:
        tasks: Lista de coroutines
        max_concurrent: Número máximo de tarefas simultâneas

    Returns:
        Lista de resultados
    """
    semaphore = asyncio.Semaphore(max_concurrent)

    async def bounded_task(task):
        async with semaphore:
            return await task

    return await asyncio.gather(*[bounded_task(task) for task in tasks])


def get_file_extension(filename: str) -> str:
    """
    Obtém extensão do arquivo

    Args:
        filename: Nome do arquivo

    Returns:
        Extensão (sem o ponto)
    """
    return Path(filename).suffix.lstrip('.')


def is_file_older_than(file_path: str, hours: int) -> bool:
    """
    Verifica se arquivo é mais antigo que X horas

    Args:
        file_path: Caminho do arquivo
        hours: Número de horas

    Returns:
        True se mais antigo, False caso contrário
    """
    if not os.path.exists(file_path):
        return False

    file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
    return datetime.now() - file_time > timedelta(hours=hours)
