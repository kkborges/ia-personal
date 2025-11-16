# IA Personal - Mobile App 📱

App mobile React Native/Expo para o assistente pessoal de IA com comunicação por voz.

## 🎯 Funcionalidades

### ✅ Implementado

- **Comunicação por Voz**: Gravação de áudio e síntese de voz (TTS)
- **Interface Intuitiva**: 4 telas principais com navegação bottom tabs
- **Modo Offline**: Respostas básicas sem conexão com internet
- **Gerenciamento de Estado**: Zustand para estado global
- **Sincronização**: Integração completa com backend via API REST
- **Configuração Flexível**: URL do backend configurável
- **Tema Dark**: Interface escura otimizada
- **Animações**: Feedback visual com animações suaves

### 📱 Telas

1. **Home**: Controle principal e botão de voz
2. **Rotinas**: Visualização de rotinas aprendidas
3. **Conversas**: Histórico de conversas com a IA
4. **Configurações**: Configuração do servidor e preferências

## 🚀 Como Executar

### Pré-requisitos

- Node.js 18+
- npm ou yarn
- Expo CLI
- Para Android: Android Studio ou dispositivo físico
- Para iOS: Xcode (apenas macOS) ou dispositivo físico

### Instalação

```bash
# Navegar para o diretório mobile
cd mobile

# Instalar dependências
npm install

# Instalar Expo CLI globalmente (se ainda não tiver)
npm install -g expo-cli
```

### Executar

```bash
# Iniciar o servidor Expo
npm start

# Ou executar diretamente no Android
npm run android

# Ou executar diretamente no iOS (macOS apenas)
npm run ios

# Ou abrir no navegador
npm run web
```

### Configuração do Backend

1. Certifique-se de que o backend está rodando
2. Descubra o IP da sua máquina na rede local:
   ```bash
   # Linux/Mac
   ifconfig | grep "inet "

   # Windows
   ipconfig
   ```
3. No app, vá em **Configurações**
4. Altere a URL do backend para: `http://SEU_IP:8000`
5. Clique em **Salvar**

**Exemplo**: Se o IP da sua máquina é `192.168.1.100`, use `http://192.168.1.100:8000`

## 📂 Estrutura do Projeto

```
mobile/
├── App.tsx                      # App principal com navegação
├── app.json                     # Configuração do Expo
├── src/
│   ├── screens/                # Telas do app
│   │   ├── HomeScreen.tsx      # Tela principal
│   │   ├── RoutinesScreen.tsx  # Rotinas aprendidas
│   │   ├── ConversationsScreen.tsx # Histórico
│   │   └── SettingsScreen.tsx  # Configurações
│   ├── components/             # Componentes reutilizáveis
│   │   ├── VoiceButton.tsx     # Botão de voz
│   │   └── StatusCard.tsx      # Card de status
│   ├── services/               # Serviços
│   │   ├── api.ts              # Cliente API
│   │   └── voiceService.ts     # Serviço de voz
│   └── store/                  # Estado global
│       └── aiStore.ts          # Store Zustand
├── package.json
└── tsconfig.json
```

## 🎤 Como Usar

### Modo Online

1. Configure a URL do backend em **Configurações**
2. Na tela **Home**, toque no botão azul do microfone
3. Fale seu comando
4. Toque novamente para parar a gravação
5. A IA processará e responderá

### Modo Offline

Se não houver conexão:
- Respostas básicas estão disponíveis
- Comandos simples como "olá", "que horas são" funcionam
- Mensagem de modo offline será exibida

### Alternar Modo Mudo

- Toque no botão **Silenciar** na tela Home
- Quando mudo, o botão ficará laranja
- Toque em **Ativar** para voltar a escutar

## 🔧 Desenvolvimento

### Adicionar Nova Tela

1. Criar componente em `src/screens/NovaScreen.tsx`
2. Adicionar rota em `App.tsx`
3. Adicionar ícone no bottom tabs

### Adicionar Novo Serviço

1. Criar arquivo em `src/services/novoService.ts`
2. Implementar lógica
3. Importar e usar nos componentes

### Gerenciar Estado

O app usa Zustand para estado global. Para adicionar novo estado:

```typescript
// src/store/aiStore.ts
interface AIStore {
  // ... existing state
  novoEstado: string;
  setNovoEstado: (value: string) => void;
}

export const useAIStore = create<AIStore>((set) => ({
  // ... existing state
  novoEstado: '',
  setNovoEstado: (value) => set({ novoEstado: value }),
}));
```

## 📦 Build para Produção

### Android (APK)

```bash
# Build APK
eas build --platform android --profile preview

# Ou usar Expo classic build
expo build:android
```

### iOS (IPA)

```bash
# Build para iOS (requer conta Apple Developer)
eas build --platform ios --profile preview
```

## 🐛 Troubleshooting

### Erro: "Cannot connect to backend"

- Verifique se o backend está rodando
- Confirme que está usando o IP correto (não `localhost`)
- Verifique se está na mesma rede Wi-Fi

### Erro: "Microphone permission denied"

- Vá em Configurações do dispositivo
- Encontre o app IA Personal
- Habilite permissão de microfone

### App não carrega

```bash
# Limpar cache
npm start -- --clear

# Reinstalar node_modules
rm -rf node_modules
npm install
```

## 🎨 Customização

### Cores

Edite as cores nos arquivos de estilo (ex: `HomeScreen.tsx`):

```typescript
const styles = StyleSheet.create({
  container: {
    backgroundColor: '#0f172a', // Altere aqui
  },
});
```

### Idioma

Para alterar o idioma do TTS, edite `src/services/voiceService.ts`:

```typescript
await Speech.speak(text, {
  language: 'en-US', // Altere para inglês
  // ou 'es-ES' para espanhol
});
```

## 📝 Próximas Funcionalidades

- [ ] Notificações push
- [ ] Widget de tela inicial
- [ ] Modo escuro/claro toggle
- [ ] Gravação de áudio em background
- [ ] Integração com Bluetooth
- [ ] Suporte a múltiplos idiomas
- [ ] Gestos customizáveis
- [ ] Backup e sincronização na nuvem

## 🤝 Contribuindo

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

MIT License - veja [LICENSE](../LICENSE) para detalhes

## 👨‍💻 Autor

**Kleber Borges**
- GitHub: [@kkborges](https://github.com/kkborges)

---

**Status**: ✅ Completo e funcional
