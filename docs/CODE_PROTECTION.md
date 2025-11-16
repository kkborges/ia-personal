# Proteção de Código - Guia Completo

Sistema completo de proteção de código reutilizável para múltiplos projetos.

## 📋 Funcionalidades

### 🔒 Proteções Implementadas

1. **Ofuscação de Código**
   - Ofuscação de strings
   - Renomeação de variáveis (com minificação)
   - Compactação de código

2. **Anti-Tampering**
   - Verificação de integridade com hash
   - Detecção de modificações
   - Manifesto de arquivos protegidos

3. **Anti-Debug**
   - Detecção de debugger
   - Detecção de DevTools
   - Proteção contra análise

4. **Licenciamento**
   - Geração de licenças
   - Verificação de licenças
   - Expiração automática

5. **Proteção Mobile**
   - Detecção de jailbreak/root
   - Detecção de emulador
   - Armazenamento seguro

---

## 🐍 Python - Backend

### Instalação

```bash
# O utilitário está em backend/utils/code_protection.py
# Não requer instalação adicional, usa bibliotecas padrão
```

### Uso Básico

#### 1. Proteger um Arquivo

```python
from utils.code_protection import CodeProtector

# Criar protetor
protector = CodeProtector()

# Proteger arquivo
protector.protect_file(
    input_file="meu_script.py",
    output_file="meu_script_protected.py",
    obfuscate=True,      # Ofuscar strings
    compile_pyc=False    # Compilar para bytecode
)
```

#### 2. Proteger Projeto Inteiro

```python
from utils.code_protection import protect_project

# Proteger todos os arquivos .py do projeto
protect_project(
    directory="./src",
    output_dir="./dist",
    patterns=["*.py"]
)
```

#### 3. Gerar e Verificar Licenças

```python
from utils.code_protection import LicenseManager

# Criar gerenciador
license_manager = LicenseManager(secret_key="minha-chave-secreta")

# Gerar licença (válida por 365 dias)
license_key = license_manager.generate_license(
    user_id="user@email.com",
    expiration_days=365
)
print(f"License: {license_key}")

# Verificar licença
result = license_manager.verify_license(license_key)
if result['valid']:
    print(f"License válida para: {result['user_id']}")
    print(f"Expira em: {result['expiration']}")
else:
    print(f"License inválida: {result['reason']}")
```

#### 4. Verificação de Integridade

```python
from utils.code_protection import CodeProtector

protector = CodeProtector()

# Criar manifesto de integridade
manifest = protector.create_integrity_manifest(
    directory="./dist",
    patterns=["*.py", "*.pyc"]
)

# Salvar manifesto
protector.save_integrity_manifest(manifest, "./dist/.code_integrity.json")

# Verificar integridade (mais tarde)
result = protector.verify_integrity("./dist")
print(f"Status: {result['status']}")
print(f"Arquivos verificados: {result['verified']}")
if result['modified']:
    print(f"Arquivos modificados: {result['modified']}")
```

### Uso via Linha de Comando

```bash
# Proteger arquivo único
python backend/utils/code_protection.py input.py output.py

# Hash de arquivo
python -c "from utils.code_protection import CodeProtector; print(CodeProtector().calculate_hash('file.py'))"
```

---

## 💻 JavaScript/TypeScript - Frontend/Mobile

### Instalação

```bash
# Instalar dependências necessárias
npm install --save-dev terser glob
```

### Uso Básico - Frontend Web

#### 1. Proteger Arquivo

```typescript
import { CodeProtector } from './utils/codeProtection';

const protector = new CodeProtector();

// Proteger arquivo
await protector.protectFile(
  'src/components/App.tsx',
  'dist/components/App.tsx',
  {
    obfuscate: true,   // Ofuscar strings
    antiDebug: true,   // Adicionar anti-debug
    minify: true       // Minificar código
  }
);
```

#### 2. Proteger Projeto

```typescript
import { protectProject } from './utils/codeProtection';

// Proteger projeto inteiro
await protectProject(
  './src',
  './dist',
  ['*.ts', '*.tsx', '*.js', '*.jsx']
);
```

#### 3. Licenciamento

```typescript
import { LicenseManager } from './utils/codeProtection';

const licenseManager = new LicenseManager('minha-chave-secreta');

// Gerar licença
const license = licenseManager.generateLicense('user@email.com', 365);
console.log('License:', license);

// Verificar licença
const result = licenseManager.verifyLicense(license);
if (result.valid) {
  console.log('Licença válida!');
} else {
  console.log('Licença inválida:', result.reason);
}
```

#### 4. Verificação de Integridade

```typescript
import { CodeProtector } from './utils/codeProtection';

const protector = new CodeProtector();

// Criar manifesto
const manifest = await protector.createIntegrityManifest('./dist');
await protector.saveIntegrityManifest(manifest, './dist/.code_integrity.json');

// Verificar integridade
const result = await protector.verifyIntegrity('./dist');
console.log('Status:', result.status);
console.log('Verificados:', result.verified);
if (result.modified) {
  console.log('Modificados:', result.modified);
}
```

### Uso Mobile - React Native

#### 1. Verificação de Licença

```typescript
import { MobileLicenseManager } from './utils/codeProtection';

// Obter instância
const licenseManager = MobileLicenseManager.getInstance();

// Salvar licença (obtida do servidor)
await licenseManager.saveLicense(licenseKey);

// Verificar licença
const result = await licenseManager.verifyLicense();
if (result.valid) {
  // App pode continuar
  console.log('Licença válida');
} else {
  // Bloquear app
  Alert.alert('Licença Inválida', result.reason);
}
```

#### 2. Hook de Proteção

```typescript
import { useLicenseProtection } from './utils/codeProtection';

function App() {
  const { checkLicense } = useLicenseProtection();

  useEffect(() => {
    const verify = async () => {
      const isValid = await checkLicense();
      if (!isValid) {
        // Redirecionar para tela de licença
        navigation.navigate('License');
      }
    };

    verify();
  }, []);

  return <YourApp />;
}
```

#### 3. Anti-Tampering

```typescript
import { AntiTampering } from './utils/codeProtection';

// Iniciar monitoramento
AntiTampering.startMonitoring(() => {
  // Callback quando tampering é detectado
  Alert.alert('Segurança', 'App foi modificado!');
  // Opcionalmente, fechar app
});

// Parar monitoramento (quando necessário)
AntiTampering.stopMonitoring();
```

#### 4. Armazenamento Seguro

```typescript
import { SecureStorage } from './utils/codeProtection';

// Salvar dado sensível
await SecureStorage.setSecureItem('api_key', 'minha-chave-secreta');

// Recuperar dado
const apiKey = await SecureStorage.getSecureItem('api_key');

// Remover dado
await SecureStorage.removeSecureItem('api_key');
```

---

## 🔧 Scripts Auxiliares

### Criar Script de Proteção

Crie um arquivo `scripts/protect.py`:

```python
#!/usr/bin/env python3
import sys
from pathlib import Path

# Adicionar path do projeto
sys.path.insert(0, str(Path(__file__).parent.parent / 'backend'))

from utils.code_protection import protect_project

if __name__ == '__main__':
    protect_project(
        directory='./backend',
        output_dir='./dist/backend',
        patterns=['*.py']
    )
```

Tornar executável:
```bash
chmod +x scripts/protect.py
./scripts/protect.py
```

### Script JavaScript

Crie `scripts/protect.js`:

```javascript
const { protectProject } = require('../frontend/web/src/utils/codeProtection');

(async () => {
  await protectProject(
    './frontend/web/src',
    './dist/frontend',
    ['*.ts', '*.tsx']
  );
})();
```

Executar:
```bash
node scripts/protect.js
```

---

## 📦 Workflow de Build Protegido

### 1. Build Backend Protegido

```bash
# 1. Build normal
python -m pip install -r requirements.txt

# 2. Proteger código
python scripts/protect.py

# 3. Testar integridade
python -c "from utils.code_protection import CodeProtector; \
           print(CodeProtector().verify_integrity('./dist/backend'))"

# 4. Deploy do código protegido
rsync -av ./dist/backend/ servidor:/app/
```

### 2. Build Frontend Protegido

```bash
# 1. Build TypeScript
npm run build

# 2. Proteger código
node scripts/protect.js

# 3. Verificar integridade
node -e "const {CodeProtector} = require('./utils/codeProtection'); \
         new CodeProtector().verifyIntegrity('./dist/frontend').then(console.log)"

# 4. Deploy
npm run deploy
```

### 3. Build Mobile Protegido

```bash
# 1. Build React Native
npm run build:android

# 2. Código já protegido em runtime
# Verificação acontece no app

# 3. Gerar APK/AAB
eas build --platform android --profile production
```

---

## 🔐 Boas Práticas

### Segurança

1. **Nunca commitar arquivos `.pyc` ou protegidos**
   ```gitignore
   *.pyc
   *_protected.py
   *_protected.js
   dist/
   .code_integrity.json
   ```

2. **Usar chaves secretas diferentes por ambiente**
   ```python
   # Desenvolvimento
   license_manager = LicenseManager(secret_key=os.getenv('DEV_SECRET'))

   # Produção
   license_manager = LicenseManager(secret_key=os.getenv('PROD_SECRET'))
   ```

3. **Renovar licenças periodicamente**
   ```python
   # Licenças de 30 dias para testes
   test_license = license_manager.generate_license('test@user.com', 30)

   # Licenças de 365 dias para produção
   prod_license = license_manager.generate_license('prod@user.com', 365)
   ```

### Desempenho

1. **Ofuscar apenas código crítico** - Ofuscação adiciona overhead
2. **Usar .pyc em produção** - Mais rápido que .py
3. **Minificar JavaScript/TypeScript** - Reduz tamanho do bundle

### Manutenção

1. **Manter manifesto de integridade atualizado**
   ```bash
   # Após cada deploy
   python -c "from utils.code_protection import CodeProtector; \
              c = CodeProtector(); \
              m = c.create_integrity_manifest('./dist'); \
              c.save_integrity_manifest(m)"
   ```

2. **Verificar integridade periodicamente**
   ```bash
   # Cron job diário
   0 2 * * * python verify_integrity.py
   ```

---

## 🚀 Exemplos Práticos

### Exemplo 1: API Protegida

```python
# api/routes_protected.py
from utils.code_protection import CodeProtector, LicenseManager

# Protetor em nível de módulo
license_manager = LicenseManager()

@app.before_request
def check_license():
    license_key = request.headers.get('X-License-Key')
    result = license_manager.verify_license(license_key)

    if not result['valid']:
        abort(403, 'Invalid license')
```

### Exemplo 2: App React Protegido

```typescript
// App.tsx
import { useEffect } from 'react';
import { useLicenseProtection } from './utils/codeProtection';

function App() {
  const { checkLicense } = useLicenseProtection();

  useEffect(() => {
    checkLicense().then(valid => {
      if (!valid) {
        window.location.href = '/license-required';
      }
    });
  }, []);

  return <YourApp />;
}
```

### Exemplo 3: Mobile App Protegido

```typescript
// App.tsx
import { AntiTampering, MobileLicenseManager } from './utils/codeProtection';

function App() {
  useEffect(() => {
    // Verificar licença
    const licenseManager = MobileLicenseManager.getInstance();
    licenseManager.verifyLicense().then(result => {
      if (!result.valid) {
        Alert.alert('License Required', result.reason);
      }
    });

    // Iniciar anti-tampering
    AntiTampering.startMonitoring(() => {
      Alert.alert('Security Alert', 'App integrity compromised!');
    });

    return () => {
      AntiTampering.stopMonitoring();
    };
  }, []);

  return <YourApp />;
}
```

---

## 🆘 Troubleshooting

### Erro: "Module not found"

**Solução:**
```bash
# Python
export PYTHONPATH="${PYTHONPATH}:$(pwd)/backend"

# Node.js
npm install
```

### Ofuscação quebrando código

**Solução:**
- Desabilitar ofuscação para arquivos problemáticos
- Usar `obfuscate=False` em `protect_file()`

### Licença não validando

**Solução:**
1. Verificar secret_key é a mesma em geração e verificação
2. Verificar licença não expirou
3. Verificar formato base64 correto

---

## 📚 Recursos Adicionais

### Bibliotecas Recomendadas

**Python:**
- `pyarmor` - Ofuscação avançada
- `cryptography` - Criptografia robusta
- `pycryptodome` - Crypto adicional

**JavaScript/TypeScript:**
- `terser` - Minificação avançada
- `javascript-obfuscator` - Ofuscação completa
- `crypto-js` - Criptografia client-side

**React Native:**
- `react-native-device-info` - Info do dispositivo
- `react-native-keychain` - Armazenamento seguro
- `react-native-jailbreak` - Detecção jailbreak

### Links Úteis

- [OWASP Mobile Security](https://owasp.org/www-project-mobile-security/)
- [Python Bytecode](https://docs.python.org/3/library/dis.html)
- [JavaScript Obfuscation](https://obfuscator.io/)

---

## 📄 Licença

Este utilitário de proteção pode ser usado em múltiplos projetos.
Mantenha a atribuição aos autores originais.

**Autor**: Kleber Borges (@kkborges)
**Projeto**: IA Personal
**Licença**: MIT
