# IA Personal - Assistente Pessoal Inteligente com Voz

Assistente pessoal de IA avançado com comunicação por voz, aprendizado contínuo, auto-monitoramento e capacidades proativas.

## 🎯 Características Principais

### 🎤 Comunicação por Voz
- **Totalmente por voz**: Interface 100% baseada em voz
- **Escuta contínua**: Sempre ativa, monitorando o ambiente
- **Modo mudo**: Pode ser silenciada quando necessário
- **Reconhecimento de contexto**: Entende quando deve responder

### 🧠 Inteligência e Aprendizado
- **Aprendizado de rotinas**: Detecta padrões e rotinas diárias
- **Sugestões proativas**: Oferece sugestões baseadas em contexto e histórico
- **Auto-monitoramento**: Analisa sua própria performance e identifica melhorias
- **Modelos adaptativos**: Aplica novos modelos de aprendizagem

### 🔄 Funcionalidades Avançadas
- **Gerenciamento de agenda**: Acesso e gestão de compromissos
- **Integração multi-plataforma**: Claude.ai, Gemini, Office365 Copilot, Alexa
- **Modo offline**: Funcionalidades básicas sem internet
- **Análise de contexto**: Trânsito, clima, notícias
- **Conversação natural**: Inicia diálogos e mantém conversas

### 🏗️ Arquitetura

```
ia-personal/
├── backend/                 # Backend Python
│   ├── api/                # Endpoints REST/WebSocket
│   ├── core/               # Lógica central
│   ├── services/           # Serviços (voz, aprendizado, etc)
│   ├── models/             # Modelos de dados e ML
│   ├── utils/              # Utilitários
│   ├── integrations/       # Integrações externas
│   └── ml/                 # Machine Learning
├── frontend/               # Frontend
│   └── web/               # Interface web
├── mobile/                 # App mobile React Native
├── docs/                   # Documentação
├── config/                 # Configurações
└── tests/                  # Testes
```

## 🚀 Tecnologias

### Backend
- **Python 3.11+**: Core do sistema
- **FastAPI**: API REST e WebSocket
- **PostgreSQL + pgvector**: Armazenamento com suporte a embeddings
- **Redis**: Cache e mensageria
- **TensorFlow/PyTorch**: Machine Learning
- **Whisper**: Speech-to-Text
- **TTS**: Text-to-Speech

### Frontend Web
- **React + TypeScript**: Interface web
- **WebSocket**: Comunicação em tempo real
- **Web Audio API**: Captura e reprodução de áudio

### Mobile
- **React Native**: App multiplataforma
- **Offline-first**: Funciona sem internet

### Infraestrutura
- **Docker**: Containerização
- **Docker Compose**: Orquestração local
- **Kubernetes**: Orquestração produção (opcional)

## 📋 Pré-requisitos

- Python 3.11+
- Node.js 18+
- Docker e Docker Compose
- PostgreSQL 15+
- Redis 7+

## 🔧 Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/kkborges/ia-personal.git
cd ia-personal
```

### 2. Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

### 3. Configuração
```bash
cp config/.env.example config/.env
# Edite config/.env com suas credenciais
```

### 4. Banco de Dados
```bash
docker-compose up -d postgres redis
python backend/manage.py migrate
```

### 5. Executar
```bash
# Backend
python backend/main.py

# Frontend (outro terminal)
cd frontend/web
npm install
npm run dev

# Mobile (outro terminal)
cd mobile
npm install
npm run android  # ou npm run ios
```

## 🎯 Módulos Principais

### 1. Voice Engine (backend/services/voice/)
- **STT**: Speech-to-Text com Whisper
- **TTS**: Text-to-Speech
- **VAD**: Voice Activity Detection
- **Wake Word**: Detecção de palavra de ativação

### 2. State Manager (backend/core/state/)
- **Listening**: Escuta contínua
- **Muted**: Modo mudo
- **Offline**: Modo offline
- **Processing**: Processando comando

### 3. Learning Engine (backend/ml/learning/)
- **Pattern Detection**: Detecção de padrões
- **Routine Learning**: Aprendizado de rotinas
- **Context Analysis**: Análise de contexto
- **Prediction**: Predições e sugestões

### 4. Self-Monitor (backend/core/monitor/)
- **Performance Tracking**: Monitoramento de performance
- **Error Detection**: Detecção de erros
- **Auto-Improvement**: Sugestões de melhoria
- **Health Check**: Verificação de saúde do sistema

### 5. Integrations (backend/integrations/)
- **Claude AI**: API Claude
- **Google Gemini**: API Gemini
- **Office365**: Copilot e Calendar
- **Alexa**: Controle de Alexa
- **Weather**: Previsão do tempo
- **Traffic**: Informações de trânsito

### 6. Proactive Engine (backend/services/proactive/)
- **Conversation Starter**: Inicia conversas
- **Suggestion Engine**: Motor de sugestões
- **Calendar Manager**: Gerenciador de agenda
- **Reminder System**: Sistema de lembretes

## 🔒 Segurança

- **Criptografia**: Dados em repouso e em trânsito
- **Autenticação**: JWT tokens
- **Autorização**: Role-based access control
- **Privacy**: Dados locais, sem envio para nuvem (opcional)

## 📊 Fluxo de Funcionamento

1. **Escuta Contínua**: VAD detecta voz
2. **Wake Word**: Verifica se foi chamada
3. **STT**: Converte voz em texto
4. **NLU**: Entende intenção
5. **Context Analysis**: Analisa contexto (rotina, importância, etc)
6. **Action**: Executa ação ou integração
7. **TTS**: Responde em voz
8. **Learning**: Aprende com a interação

## 🎓 Aprendizado de Rotinas

A IA aprende automaticamente:
- Horários de atividades recorrentes
- Locais frequentes
- Preferências pessoais
- Padrões de comportamento
- Contexto de uso

Exemplo:
```
Sexta-feira 08:30 → IA detecta padrão
Sexta-feira 08:35 → "Kleber, você costuma sair às 08:45 para a natação das meninas.
                     O trânsito está 20% mais intenso. Quer sair mais cedo?"
```

## 📱 Interfaces

### Web
- Dashboard com status da IA
- Visualização de rotinas aprendidas
- Configurações e preferências
- Histórico de conversas
- Métricas de performance

### Mobile
- Controle de voz
- Notificações push
- Modo offline completo
- Widget de status

## 🧪 Testes

```bash
# Backend
pytest tests/

# Frontend
npm run test

# E2E
npm run test:e2e
```

## 📝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

MIT License - veja LICENSE para detalhes

## 👨‍💻 Autor

**Kleber Borges**
- GitHub: [@kkborges](https://github.com/kkborges)

## 🗺️ Roadmap

- [x] Arquitetura base
- [ ] Sistema de voz (STT/TTS)
- [ ] Gerenciamento de estados
- [ ] Aprendizado de rotinas
- [ ] Auto-monitoramento
- [ ] Integrações externas
- [ ] Frontend web
- [ ] App mobile
- [ ] Modo offline
- [ ] Deploy em produção

---

**Status**: 🚧 Em desenvolvimento ativo
