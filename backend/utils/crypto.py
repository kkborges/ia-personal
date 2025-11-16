"""
Cryptography utilities
"""
import hashlib
import secrets
from typing import Optional
from datetime import datetime, timedelta
import jwt
from core.config import settings


def hash_password(password: str, salt: Optional[str] = None) -> tuple[str, str]:
    """
    Gera hash de senha com salt

    Args:
        password: Senha a hashear
        salt: Salt (opcional, gera novo se não fornecido)

    Returns:
        Tupla (hash, salt)
    """
    if not salt:
        salt = secrets.token_hex(32)

    # Combinar senha com salt
    pwd_salt = f"{password}{salt}".encode('utf-8')

    # Gerar hash SHA-256
    hash_pwd = hashlib.sha256(pwd_salt).hexdigest()

    return hash_pwd, salt


def verify_password(password: str, hashed_password: str, salt: str) -> bool:
    """
    Verifica se senha corresponde ao hash

    Args:
        password: Senha a verificar
        hashed_password: Hash armazenado
        salt: Salt usado no hash

    Returns:
        True se corresponde, False caso contrário
    """
    hash_pwd, _ = hash_password(password, salt)
    return hash_pwd == hashed_password


def generate_token(
    data: dict,
    expires_delta: Optional[timedelta] = None,
    secret_key: Optional[str] = None
) -> str:
    """
    Gera JWT token

    Args:
        data: Dados a incluir no token
        expires_delta: Tempo de expiração (opcional)
        secret_key: Chave secreta (opcional, usa settings se não fornecido)

    Returns:
        JWT token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(hours=settings.JWT_EXPIRATION_HOURS)

    to_encode.update({"exp": expire})

    secret = secret_key or settings.JWT_SECRET_KEY
    encoded_jwt = jwt.encode(to_encode, secret, algorithm=settings.JWT_ALGORITHM)

    return encoded_jwt


def verify_token(
    token: str,
    secret_key: Optional[str] = None
) -> Optional[dict]:
    """
    Verifica e decodifica JWT token

    Args:
        token: JWT token
        secret_key: Chave secreta (opcional, usa settings se não fornecido)

    Returns:
        Dados do token ou None se inválido
    """
    try:
        secret = secret_key or settings.JWT_SECRET_KEY
        payload = jwt.decode(token, secret, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def generate_random_key(length: int = 32) -> str:
    """
    Gera chave aleatória

    Args:
        length: Tamanho da chave em bytes

    Returns:
        Chave hexadecimal
    """
    return secrets.token_hex(length)


def generate_api_key(prefix: str = "sk") -> str:
    """
    Gera API key

    Args:
        prefix: Prefixo da chave

    Returns:
        API key formatada
    """
    random_part = secrets.token_urlsafe(32)
    return f"{prefix}_{random_part}"


def hash_file(file_path: str) -> str:
    """
    Gera hash SHA-256 de arquivo

    Args:
        file_path: Caminho do arquivo

    Returns:
        Hash hexadecimal
    """
    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)

    return sha256_hash.hexdigest()
