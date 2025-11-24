#!/bin/bash

# Script para iniciar o backend da IA Personal

set -e

echo "🚀 Iniciando IA Personal Backend..."

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Verificar se estamos no diretório correto
if [ ! -f "main.py" ]; then
    echo -e "${RED}❌ Erro: Execute este script do diretório backend/${NC}"
    exit 1
fi

# Verificar se .env existe
if [ ! -f "../config/.env" ] && [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  Arquivo .env não encontrado. Copiando .env.example...${NC}"
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo -e "${GREEN}✓ Arquivo .env criado. IMPORTANTE: Configure as variáveis necessárias!${NC}"
    else
        echo -e "${RED}❌ .env.example não encontrado${NC}"
        exit 1
    fi
fi

# Verificar se venv existe
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Ambiente virtual não encontrado. Criando...${NC}"
    python3 -m venv venv
    echo -e "${GREEN}✓ Ambiente virtual criado${NC}"
fi

# Ativar venv
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Verificar/instalar dependências
if [ ! -f "venv/.dependencies_installed" ]; then
    echo "📦 Instalando dependências..."
    pip install -r requirements.txt
    touch venv/.dependencies_installed
    echo -e "${GREEN}✓ Dependências instaladas${NC}"
else
    echo "✓ Dependências já instaladas"
fi

# Criar diretórios necessários
echo "📁 Criando diretórios..."
mkdir -p ../data/models ../data/temp/audio ../data/embeddings logs

# Verificar se PostgreSQL e Redis estão rodando
echo "🔍 Verificando serviços..."

# PostgreSQL
if ! nc -z localhost 5432 2>/dev/null; then
    echo -e "${YELLOW}⚠️  PostgreSQL não está rodando na porta 5432${NC}"
    echo "   Execute: docker-compose up -d postgres"
fi

# Redis
if ! nc -z localhost 6379 2>/dev/null; then
    echo -e "${YELLOW}⚠️  Redis não está rodando na porta 6379${NC}"
    echo "   Execute: docker-compose up -d redis"
fi

# Iniciar servidor
echo ""
echo -e "${GREEN}🎯 Iniciando servidor FastAPI...${NC}"
echo "   URL: http://localhost:8000"
echo "   Docs: http://localhost:8000/docs"
echo "   Pressione Ctrl+C para parar"
echo ""

python main.py
