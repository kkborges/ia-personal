# Guia de Instalação e Configuração

## Pré-requisitos

- Python 3.11 ou superior
- Node.js 18 ou superior
- Docker e Docker Compose
- PostgreSQL 15+ (ou usar Docker)
- Redis 7+ (ou usar Docker)

## Instalação Rápida (Docker)

A forma mais rápida de executar o projeto é usando Docker Compose:

```bash
# Clone o repositório
git clone https://github.com/kkborges/ia-personal.git
cd ia-personal

# Configure variáveis de ambiente
cp config/.env.example config/.env
# Edite config/.env com suas credenciais

# Inicie todos os serviços
docker-compose up -d

# Verifique os logs
docker-compose logs -f backend
```

A aplicação estará disponível em:
- Backend API: http://localhost:8000
- Frontend Web: http://localhost:3000
- PostgreSQL: localhost:5432
- Redis: localhost:6379

## Instalação Manual

### 1. Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt

# Configurar variáveis de ambiente
cp ../config/.env.example ../config/.env
# Edite ../config/.env com suas credenciais
```

### 2. Banco de Dados

#### Usando Docker
```bash
docker-compose up -d postgres redis
```

#### Instalação Local

**PostgreSQL:**
```bash
# Instalar PostgreSQL
sudo apt-get install postgresql postgresql-contrib

# Criar banco de dados
sudo -u postgres createdb ia_personal
sudo -u postgres createuser ia_user

# Instalar extensão pgvector
sudo apt-get install postgresql-15-pgvector

# Executar script de inicialização
psql -U ia_user -d ia_personal -f config/init.sql
```

**Redis:**
```bash
# Instalar Redis
sudo apt-get install redis-server

# Iniciar Redis
sudo systemctl start redis-server
```

### 3. Frontend Web

```bash
cd frontend/web

# Instalar dependências
npm install

# Configurar variáveis de ambiente
echo "VITE_API_URL=http://localhost:8000" > .env.local

# Executar em modo desenvolvimento
npm run dev
```

### 4. Mobile App

```bash
cd mobile

# Instalar dependências
npm install

# Executar
npm run android  # Para Android
npm run ios      # Para iOS
```

## Configuração de APIs Externas

### OpenAI (Whisper e TTS)
1. Crie uma conta em https://platform.openai.com/
2. Gere uma API key
3. Adicione em `config/.env`:
   ```
   OPENAI_API_KEY=sk-...
   ```

### Anthropic (Claude)
1. Crie uma conta em https://console.anthropic.com/
2. Gere uma API key
3. Adicione em `config/.env`:
   ```
   ANTHROPIC_API_KEY=sk-ant-...
   ```

### Google AI (Gemini)
1. Acesse https://makersuite.google.com/app/apikey
2. Gere uma API key
3. Adicione em `config/.env`:
   ```
   GOOGLE_AI_API_KEY=...
   ```

### Office 365
1. Registre um app em https://portal.azure.com/
2. Configure permissões: Calendars.ReadWrite, Mail.Send
3. Adicione credenciais em `config/.env`:
   ```
   O365_CLIENT_ID=...
   O365_CLIENT_SECRET=...
   O365_TENANT_ID=...
   ```

### Google Maps (Trânsito)
1. Habilite Maps API em https://console.cloud.google.com/
2. Gere API key
3. Adicione em `config/.env`:
   ```
   GOOGLE_MAPS_API_KEY=...
   ```

## Executando o Projeto

### Modo Desenvolvimento

**Backend:**
```bash
cd backend
python main.py
```

**Frontend:**
```bash
cd frontend/web
npm run dev
```

**Celery Worker (tarefas assíncronas):**
```bash
cd backend
celery -A core.celery_app worker --loglevel=info
```

### Modo Produção

**Com Docker:**
```bash
docker-compose -f docker-compose.prod.yml up -d
```

**Manual:**
```bash
# Backend
cd backend
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

# Frontend (build)
cd frontend/web
npm run build
# Servir com nginx ou outro servidor
```

## Testes

### Backend
```bash
cd backend
pytest tests/ -v
```

### Frontend
```bash
cd frontend/web
npm run test
```

## Troubleshooting

### Erro: "Module not found"
```bash
# Backend
pip install -r requirements.txt

# Frontend
npm install
```

### Erro: "Connection refused" (PostgreSQL)
```bash
# Verificar se PostgreSQL está rodando
sudo systemctl status postgresql

# Iniciar se necessário
sudo systemctl start postgresql
```

### Erro: "Permission denied" (Redis)
```bash
# Verificar permissões
sudo chown -R redis:redis /var/lib/redis
sudo systemctl restart redis-server
```

### Erro: "Port already in use"
```bash
# Verificar processos na porta
lsof -i :8000
lsof -i :3000

# Matar processo se necessário
kill -9 <PID>
```

### Whisper demora muito para carregar
Use um modelo menor:
```bash
# Em config/.env
WHISPER_MODEL=tiny  # ou base, small
```

### Alta utilização de memória
Ajuste configurações:
```bash
# Em config/.env
CACHE_MAX_SIZE=500
WHISPER_MODEL=tiny
```

## Próximos Passos

Após a instalação, consulte:
- [ARCHITECTURE.md](ARCHITECTURE.md) - Entender a arquitetura
- [API.md](API.md) - Documentação da API
- [CONTRIBUTING.md](CONTRIBUTING.md) - Como contribuir

## Suporte

- Issues: https://github.com/kkborges/ia-personal/issues
- Discussões: https://github.com/kkborges/ia-personal/discussions
