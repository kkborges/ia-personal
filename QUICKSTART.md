# Quick Start Guide

## 🚀 Início Rápido (Desenvolvimento)

### Backend

**Opção 1: Script automatizado**
```bash
cd backend
./start.sh
```

**Opção 2: Docker Compose (Recomendado)**
```bash
# Iniciar todos os serviços
docker-compose up -d

# Ver logs
docker-compose logs -f backend
```

**Opção 3: Manual**
```bash
# 1. Iniciar PostgreSQL e Redis
docker-compose up -d postgres redis

# 2. Backend
cd backend
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt

# 3. Configurar .env
cp .env.example .env
# Edite .env com suas configurações

# 4. Iniciar
python main.py
```

Backend estará em: http://localhost:8000
API Docs: http://localhost:8000/docs

### Frontend Web

```bash
cd frontend/web
npm install
npm run dev
```

Frontend estará em: http://localhost:3000

### Mobile

```bash
cd mobile
npm install
npm start
```

## 🐛 Troubleshooting

### Backend não inicia

```bash
# Verificar portas
lsof -i :8000  # Backend
lsof -i :5432  # PostgreSQL
lsof -i :6379  # Redis

# Verificar serviços Docker
docker-compose ps

# Ver logs
docker-compose logs backend
```

### Frontend não conecta

1. Verifique se backend está rodando:
```bash
curl http://localhost:8000/health
```

2. Limpe cache do navegador (Ctrl+Shift+Delete)

3. Verifique console do navegador (F12)

### CORS errors

Se ver erros de CORS no navegador:

1. Verifique `ALLOWED_ORIGINS` em `.env`:
```bash
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

2. Reinicie o backend

3. Limpe cache do navegador

### ModuleNotFoundError

```bash
# Reinstalar dependências
cd backend
pip install -r requirements.txt --force-reinstall
```

### Database connection error

```bash
# Reiniciar PostgreSQL
docker-compose restart postgres

# Verificar se está rodando
docker-compose ps postgres
```

## 📝 Variáveis Essenciais

Mínimo necessário no `.env`:

```bash
DATABASE_URL=postgresql://ia_user:changeme123@localhost:5432/ia_personal
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=sua-chave-secreta-minimo-32-caracteres
JWT_SECRET_KEY=sua-jwt-secret-minimo-32-caracteres
```

## 🔧 Comandos Úteis

```bash
# Parar todos os containers
docker-compose down

# Parar e remover volumes (limpar dados)
docker-compose down -v

# Rebuild backend
docker-compose build backend

# Ver logs em tempo real
docker-compose logs -f

# Executar comando no container
docker-compose exec backend python -c "print('Hello')"

# Limpar tudo
docker-compose down -v
rm -rf backend/venv
rm -rf frontend/web/node_modules
rm -rf mobile/node_modules
```

## 🎯 Verificação Rápida

Se algo não funciona, execute:

```bash
# 1. Backend
curl http://localhost:8000/health
# Deve retornar: {"status":"healthy"...}

# 2. PostgreSQL
docker-compose exec postgres pg_isready
# Deve retornar: accepting connections

# 3. Redis
docker-compose exec redis redis-cli ping
# Deve retornar: PONG

# 4. Frontend
curl http://localhost:3000
# Deve retornar HTML
```

## 📚 Documentação Completa

- [README.md](README.md) - Visão geral
- [docs/SETUP.md](docs/SETUP.md) - Instalação detalhada
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - Arquitetura
- [CONTRIBUTING.md](CONTRIBUTING.md) - Guia de contribuição
