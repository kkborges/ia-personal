"""
Data validation utilities
"""
import re
from typing import Any, Dict, Optional
from datetime import datetime


def validate_email(email: str) -> bool:
    """
    Valida formato de email

    Args:
        email: Email a validar

    Returns:
        True se válido, False caso contrário
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_phone(phone: str, country: str = "BR") -> bool:
    """
    Valida formato de telefone

    Args:
        phone: Telefone a validar
        country: Código do país (padrão BR)

    Returns:
        True se válido, False caso contrário
    """
    # Remove caracteres não numéricos
    phone_digits = re.sub(r'\D', '', phone)

    if country == "BR":
        # Formato brasileiro: (XX) XXXXX-XXXX ou (XX) XXXX-XXXX
        return len(phone_digits) in [10, 11]

    # Para outros países, apenas verifica se tem dígitos
    return len(phone_digits) >= 8


def validate_api_key(api_key: str, prefix: Optional[str] = None) -> bool:
    """
    Valida formato de API key

    Args:
        api_key: API key a validar
        prefix: Prefixo esperado (opcional)

    Returns:
        True se válido, False caso contrário
    """
    if not api_key or len(api_key) < 20:
        return False

    if prefix and not api_key.startswith(prefix):
        return False

    return True


def validate_url(url: str) -> bool:
    """
    Valida formato de URL

    Args:
        url: URL a validar

    Returns:
        True se válido, False caso contrário
    """
    pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$'
    return bool(re.match(pattern, url))


def validate_time_format(time_str: str, format: str = "%H:%M") -> bool:
    """
    Valida formato de hora

    Args:
        time_str: String de hora a validar
        format: Formato esperado (padrão %H:%M)

    Returns:
        True se válido, False caso contrário
    """
    try:
        datetime.strptime(time_str, format)
        return True
    except ValueError:
        return False


def sanitize_input(text: str, max_length: int = 1000) -> str:
    """
    Sanitiza input de texto

    Args:
        text: Texto a sanitizar
        max_length: Tamanho máximo permitido

    Returns:
        Texto sanitizado
    """
    # Remove caracteres de controle
    text = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', text)

    # Limita tamanho
    text = text[:max_length]

    # Remove espaços extras
    text = ' '.join(text.split())

    return text.strip()


def validate_json_structure(data: Dict[str, Any], required_keys: list) -> bool:
    """
    Valida estrutura de JSON

    Args:
        data: Dicionário a validar
        required_keys: Lista de chaves obrigatórias

    Returns:
        True se válido, False caso contrário
    """
    return all(key in data for key in required_keys)
