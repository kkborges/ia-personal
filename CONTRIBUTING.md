# Guia de Contribuição

Obrigado por considerar contribuir com o IA Personal! 🎉

## Como Contribuir

### 1. Fork e Clone

```bash
# Fork o repositório no GitHub
# Clone seu fork
git clone https://github.com/SEU_USUARIO/ia-personal.git
cd ia-personal

# Adicione o repositório original como upstream
git remote add upstream https://github.com/kkborges/ia-personal.git
```

### 2. Crie uma Branch

```bash
# Atualize seu main
git checkout main
git pull upstream main

# Crie uma branch para sua feature
git checkout -b feature/minha-nova-feature
# ou
git checkout -b fix/correcao-de-bug
```

### 3. Desenvolva

- Escreva código limpo e bem documentado
- Siga as convenções de código do projeto
- Adicione testes quando apropriado
- Atualize a documentação se necessário

### 4. Teste

```bash
# Backend
cd backend
pytest tests/ -v

# Frontend
cd frontend/web
npm run lint
npm run build

# Mobile
cd mobile
npm run test
```

### 5. Commit

Use mensagens de commit semânticas:

```bash
git commit -m "feat: adiciona nova funcionalidade X"
git commit -m "fix: corrige bug Y"
git commit -m "docs: atualiza README"
git commit -m "refactor: refatora módulo Z"
git commit -m "test: adiciona testes para W"
```

Tipos de commit:
- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Documentação
- `style`: Formatação, ponto e vírgula faltando, etc
- `refactor`: Refatoração de código
- `test`: Adição de testes
- `chore`: Atualização de tarefas de build, configurações, etc

### 6. Push e Pull Request

```bash
# Push para seu fork
git push origin feature/minha-nova-feature

# Abra um Pull Request no GitHub
```

## Padrões de Código

### Python (Backend)

- Use **type hints** sempre que possível
- Docstrings em formato Google style
- Máximo 88 caracteres por linha (Black formatter)
- Use **async/await** para operações I/O

```python
async def example_function(param: str) -> dict:
    """
    Descrição breve da função.

    Args:
        param: Descrição do parâmetro

    Returns:
        Descrição do retorno
    """
    result = await some_async_operation(param)
    return {"status": "success", "data": result}
```

### TypeScript (Frontend/Mobile)

- Use **TypeScript** estrito
- Componentes funcionais com hooks
- Nomeie componentes com PascalCase
- Arquivos com camelCase

```typescript
interface Props {
  title: string;
  onPress: () => void;
}

export const MyComponent: React.FC<Props> = ({ title, onPress }) => {
  const [state, setState] = useState<string>('');

  return (
    <button onClick={onPress}>
      {title}
    </button>
  );
};
```

## Estrutura de Commits

### Mensagem Completa

```
tipo(escopo): descrição curta

Descrição mais longa do que foi feito e por quê.

BREAKING CHANGE: descrição de mudanças incompatíveis
Fixes #123
```

Exemplo:

```
feat(voice): adiciona suporte a múltiplos idiomas

Implementa detecção automática de idioma e permite
configurar idioma preferido nas configurações.

Suporta: português, inglês, espanhol

Fixes #45
```

## Testes

### Backend

```python
# tests/test_feature.py
import pytest

def test_example_function():
    """Test example function"""
    result = example_function("test")
    assert result["status"] == "success"

@pytest.mark.asyncio
async def test_async_function():
    """Test async function"""
    result = await async_function()
    assert result is not None
```

### Frontend/Mobile

```typescript
// __tests__/Component.test.tsx
import { render, screen } from '@testing-library/react';
import { MyComponent } from './MyComponent';

describe('MyComponent', () => {
  it('renders correctly', () => {
    render(<MyComponent title="Test" onPress={() => {}} />);
    expect(screen.getByText('Test')).toBeInTheDocument();
  });
});
```

## Documentação

- Atualize README.md se adicionar funcionalidades
- Documente APIs públicas
- Adicione exemplos de uso
- Atualize ARCHITECTURE.md para mudanças estruturais

## Code Review

Seu PR será revisado quanto a:
- Qualidade do código
- Testes adequados
- Documentação
- Compatibilidade com código existente
- Performance
- Segurança

## Issues

### Reportar Bugs

Use o template de bug report:

```markdown
**Descrição**
Descrição clara do bug

**Para Reproduzir**
1. Vá para '...'
2. Clique em '....'
3. Role até '....'
4. Veja o erro

**Comportamento Esperado**
O que deveria acontecer

**Screenshots**
Se aplicável

**Ambiente**
- OS: [ex. Ubuntu 22.04]
- Python: [ex. 3.11]
- Node: [ex. 18.0]
```

### Sugerir Features

Use o template de feature request:

```markdown
**Problema a Resolver**
Descrição do problema que esta feature resolveria

**Solução Proposta**
Descrição da solução

**Alternativas Consideradas**
Outras abordagens que você considerou

**Contexto Adicional**
Qualquer outra informação relevante
```

## Configuração do Ambiente

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Dev dependencies
```

### Frontend

```bash
cd frontend/web
npm install
```

### Mobile

```bash
cd mobile
npm install
```

## Ferramentas Úteis

- **Black**: Formatador Python
- **isort**: Organizador de imports Python
- **mypy**: Type checker Python
- **ESLint**: Linter JavaScript/TypeScript
- **Prettier**: Formatador JavaScript/TypeScript

## Dúvidas?

- Abra uma issue com a tag `question`
- Entre em contato: [GitHub Discussions](https://github.com/kkborges/ia-personal/discussions)

## Licença

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a licença MIT do projeto.

---

**Obrigado por contribuir! 🚀**
