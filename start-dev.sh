#!/bin/bash

# Script rápido para desenvolvimento - sem verificações

cd backend

# Criar .env se não existir
if [ ! -f .env ]; then
    cp .env.example .env
fi

# Criar diretórios
mkdir -p data/{models,temp/audio,embeddings} logs

# Configurar variáveis mínimas
export DATABASE_URL=${DATABASE_URL:-"postgresql://ia_user:changeme123@localhost:5432/ia_personal"}
export REDIS_URL=${REDIS_URL:-"redis://localhost:6379/0"}
export SECRET_KEY=${SECRET_KEY:-"dev-secret-key-minimum-32-characters-long"}
export JWT_SECRET_KEY=${JWT_SECRET_KEY:-"dev-jwt-secret-minimum-32-characters"}
export ENVIRONMENT="development"
export DEBUG="True"

# Iniciar servidor
echo "🚀 Starting backend on http://localhost:8000"
python3 main.py
