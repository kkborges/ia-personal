# Scripts de Proteção de Código

Coleção de scripts para proteger e verificar código.

## 📁 Arquivos

| Script | Descrição |
|--------|-----------|
| `protect_backend.py` | Protege código Python do backend |
| `protect_frontend.js` | Protege código JavaScript/TypeScript do frontend |
| `verify_integrity.py` | Verifica integridade de código protegido |

## 🐍 Python - Backend

### protect_backend.py

**Proteger código:**

```bash
# Uso básico
./scripts/protect_backend.py

# Com opções customizadas
./scripts/protect_backend.py \
  --input ./backend \
  --output ./dist/backend \
  --patterns "*.py" \
  --verify

# Proteger apenas módulos específicos
./scripts/protect_backend.py \
  --input ./backend/core \
  --output ./dist/backend/core \
  --verify
```

**Gerar licença:**

```bash
# Gerar licença de 1 ano
./scripts/protect_backend.py \
  --generate-license user@email.com \
  --license-days 365

# Gerar licença de teste (30 dias)
./scripts/protect_backend.py \
  --generate-license test@email.com \
  --license-days 30
```

**Opções:**

```
--input, -i       Diretório de entrada (padrão: ./backend)
--output, -o      Diretório de saída (padrão: ./dist/backend)
--patterns, -p    Padrões de arquivos (padrão: *.py)
--verify, -v      Verificar integridade após proteção
--generate-license, -l    Gerar licença para usuário
--license-days    Dias de validade (padrão: 365)
```

## 💻 JavaScript/TypeScript - Frontend

### protect_frontend.js

**Proteger código:**

```bash
# Uso básico
node scripts/protect_frontend.js

# Com opções customizadas
node scripts/protect_frontend.js \
  --input ./frontend/web/src \
  --output ./dist/frontend \
  --patterns "*.ts,*.tsx" \
  --verify

# Proteger apenas componentes
node scripts/protect_frontend.js \
  --input ./frontend/web/src/components \
  --output ./dist/frontend/components \
  --verify
```

**Gerar licença:**

```bash
# Gerar licença de 1 ano
node scripts/protect_frontend.js \
  --generate-license user@email.com \
  --license-days 365

# Gerar licença de teste (30 dias)
node scripts/protect_frontend.js \
  --generate-license test@email.com \
  --license-days 30
```

**Opções:**

```
--input, -i       Diretório de entrada (padrão: ./frontend/web/src)
--output, -o      Diretório de saída (padrão: ./dist/frontend)
--patterns, -p    Padrões de arquivos (padrão: *.ts,*.tsx,*.js,*.jsx)
--verify, -v      Verificar integridade após proteção
--generate-license, -l    Gerar licença para usuário
--license-days    Dias de validade (padrão: 365)
--help, -h        Exibir ajuda
```

## 🔍 Verificação de Integridade

### verify_integrity.py

**Verificar integridade:**

```bash
# Verificação básica
./scripts/verify_integrity.py ./dist/backend

# Com manifesto customizado
./scripts/verify_integrity.py ./dist/backend \
  --manifest ./custom_manifest.json

# Saída JSON
./scripts/verify_integrity.py ./dist/backend --json

# Com alerta (retorna erro se comprometido)
./scripts/verify_integrity.py ./dist/backend --alert
```

**Opções:**

```
directory         Diretório a verificar (obrigatório)
--manifest, -m    Arquivo de manifesto customizado
--json, -j        Saída em formato JSON
--alert, -a       Retornar erro se integridade comprometida
```

**Exemplo de saída:**

```
======================================================================
VERIFICAÇÃO DE INTEGRIDADE
======================================================================
Diretório: ./dist/backend
Verificado em: 2025-01-16T10:30:00.000000
======================================================================
Status: OK
Arquivos verificados: 42
======================================================================
✅ Integridade OK!
======================================================================
```

## 🔄 Workflow Completo

### Build de Produção

```bash
#!/bin/bash

# 1. Proteger backend
echo "Protegendo backend..."
./scripts/protect_backend.py \
  --input ./backend \
  --output ./dist/backend \
  --verify

# 2. Proteger frontend
echo "Protegendo frontend..."
node scripts/protect_frontend.js \
  --input ./frontend/web/src \
  --output ./dist/frontend \
  --verify

# 3. Criar manifesto combinado (opcional)
echo "Criando manifesto geral..."
./scripts/verify_integrity.py ./dist --json > ./dist/integrity.json

echo "✅ Build protegido concluído!"
```

### Verificação Automática (Cron)

```bash
#!/bin/bash
# Adicionar ao crontab: 0 */6 * * *

# Verificar integridade a cada 6 horas
./scripts/verify_integrity.py /app/backend --alert

if [ $? -ne 0 ]; then
  echo "ALERTA: Integridade comprometida!" | mail -s "Security Alert" admin@example.com
fi
```

### CI/CD Integration

```yaml
# .github/workflows/protect-and-deploy.yml

name: Protect and Deploy

on:
  push:
    branches: [main]

jobs:
  protect-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'

      - name: Setup Node.js
        uses: actions/setup-node@v2
        with:
          node-version: '18'

      - name: Protect Backend
        run: |
          python scripts/protect_backend.py \
            --input ./backend \
            --output ./dist/backend \
            --verify

      - name: Protect Frontend
        run: |
          npm install
          node scripts/protect_frontend.js \
            --input ./frontend/web/src \
            --output ./dist/frontend \
            --verify

      - name: Deploy
        run: |
          # Deploy do código protegido
          rsync -av ./dist/ ${{ secrets.DEPLOY_SERVER }}:/app/
```

## 🔐 Variáveis de Ambiente

Configurar variáveis de ambiente para segurança:

```bash
# .env (não commitar!)
LICENSE_SECRET_KEY=sua-chave-secreta-super-segura-aqui
INTEGRITY_CHECK_ENABLED=true
PROTECTION_LEVEL=high
```

Usar no script:

```python
import os

secret_key = os.getenv('LICENSE_SECRET_KEY', 'default-fallback-key')
license_manager = LicenseManager(secret_key=secret_key)
```

## 📝 Logs

Os scripts geram logs detalhados. Redirecionar para arquivo:

```bash
# Log completo
./scripts/protect_backend.py --verify 2>&1 | tee protection.log

# Apenas erros
./scripts/verify_integrity.py ./dist 2> errors.log
```

## 🆘 Troubleshooting

### Permissão negada

```bash
chmod +x scripts/*.py
chmod +x scripts/*.js
```

### Módulo não encontrado

```bash
# Python
export PYTHONPATH="${PYTHONPATH}:$(pwd)/backend"

# Node.js
cd frontend/web && npm install
```

### Erro de encoding

```bash
# Garantir UTF-8
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
```

## 📚 Mais Informações

Consulte a documentação completa em:
- `docs/CODE_PROTECTION.md` - Documentação detalhada
- `backend/utils/code_protection.py` - Código fonte Python
- `frontend/web/src/utils/codeProtection.ts` - Código fonte TypeScript
