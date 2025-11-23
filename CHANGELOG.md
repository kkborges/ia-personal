# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [1.1.0] - 2025-01-13

### ✨ Adicionado

#### Backend
- GitHub Actions CI/CD pipeline completo
- Middleware de segurança com:
  - Rate limiting (60 req/min por IP)
  - Security headers (X-Frame-Options, CSP, etc)
  - CORS configurável
- Sistema de logging estruturado com JSON
- Testes unitários e integração
- Pytest configurado com coverage
- Guia de contribuição (CONTRIBUTING.md)
- Arquivo .env.example documentado

#### Frontend Web
- Suporte a ESLint 9
- TypeScript 5.7.2

#### Mobile
- Suporte a testes com Jest
- TypeScript 5.7.2

### ⬆️ Atualizado

#### Backend (Python)
- FastAPI: 0.109.0 → 0.115.5
- Uvicorn: 0.27.0 → 0.32.1
- Pydantic: 2.6.0 → 2.10.3
- OpenAI: 1.10.0 → 1.57.4
- Anthropic: 0.18.1 → 0.39.0
- Google Generative AI: 0.3.2 → 0.8.3
- SQLAlchemy: 2.0.25 → 2.0.36
- Redis: 5.0.1 → 5.2.1
- Pytest: 8.0.0 → 8.3.4
- Sentry SDK: 1.40.0 → 2.19.2
- NumPy: 1.26.3 → 2.2.1
- Transformers: 4.37.2 → 4.47.1
- Torch: 2.2.0 → 2.5.1
- Langchain: 0.1.5 → 0.3.14
- Celery: 5.3.6 → 5.4.0
- E mais 20+ dependências atualizadas

#### Frontend Web
- React: 18.2.0 → 18.3.1
- React Router DOM: 6.21.0 → 7.1.1
- Axios: 1.6.5 → 1.7.9
- React Query: 5.17.15 → 5.62.7
- Zustand: 4.4.7 → 5.0.2
- Tailwind CSS: 3.4.1 → 4.0.0
- Lucide React: 0.314.0 → 0.468.0
- Vite: 5.0.11 → 6.0.3
- TypeScript: 5.3.3 → 5.7.2
- ESLint: 8.56.0 → 9.17.0

#### Mobile
- Expo: ~50.0.14 → ~52.0.0
- React: 18.2.0 → 18.3.1
- React Native: 0.73.6 → 0.76.5
- React Navigation: 6.x → 7.x
- Axios: 1.6.5 → 1.7.9
- Zustand: 4.4.7 → 5.0.2
- TypeScript: 5.3.3 → 5.7.2

### 🔒 Segurança

- Implementado rate limiting por IP
- Adicionados security headers HTTP
- Melhorado tratamento de erros e logging
- Atualizadas dependências com vulnerabilidades conhecidas
- CORS configurável por ambiente

### 🐛 Corrigido

- Corrigido import de logging no main.py
- Melhorado tratamento de erros em WebSocket
- Adicionado cleanup adequado no shutdown

### 📝 Documentação

- Adicionado CONTRIBUTING.md com guia completo
- Melhorado README com badges e seções
- Adicionado CHANGELOG.md
- Documentação de arquitetura atualizada

### 🔧 Infraestrutura

- CI/CD com GitHub Actions
- Testes automatizados em PRs
- Docker build validation
- Coverage tracking

---

## [1.0.0] - 2025-01-13

### ✨ Inicial

#### Backend
- Sistema completo de processamento de voz (STT/TTS)
- Gerenciamento de estados (listening, muted, offline, processing)
- Aprendizado de rotinas com detecção de padrões
- Auto-monitoramento de performance
- Motor de sugestões proativas
- Integrações: Claude AI, Gemini, Office365, Alexa
- API REST e WebSocket
- PostgreSQL + pgvector

#### Frontend Web
- Dashboard de controle
- Visualização de rotinas
- Interface responsiva
- Tema dark

#### Mobile
- App React Native/Expo completo
- Comunicação por voz
- Modo offline
- 4 telas principais

#### Infraestrutura
- Docker Compose
- PostgreSQL com pgvector
- Redis para cache
- Documentação completa
