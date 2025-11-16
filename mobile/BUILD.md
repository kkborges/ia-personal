# Guia de Build - IA Personal Mobile

Este documento descreve como fazer build do aplicativo mobile para Android e iOS.

## Pré-requisitos

### Geral
- Node.js 18+
- npm ou yarn
- Conta Expo (para EAS Build)

### Android
- Android Studio (opcional, para emulador)
- Java JDK 17+

### iOS (apenas macOS)
- Xcode 14+
- CocoaPods
- Conta Apple Developer (para build em dispositivo real)

## Instalação

```bash
# Instalar dependências
npm install

# Instalar EAS CLI globalmente
npm install -g eas-cli

# Login no Expo
eas login
```

## Configuração

### 1. Variáveis de Ambiente

Copie `.env.example` para `.env` e configure:

```bash
cp .env.example .env
```

Edite `.env` com suas configurações:
```env
EXPO_PUBLIC_API_URL=http://your-backend-url:8000
EXPO_PUBLIC_WS_URL=ws://your-backend-url:8000/ws
```

### 2. Configurar EAS Project ID

No arquivo `app.config.js`, atualize:
```javascript
extra: {
  eas: {
    projectId: "seu-project-id-aqui"
  }
}
```

Para obter o project ID:
```bash
eas project:info
```

## Desenvolvimento

### Executar em Desenvolvimento

```bash
# Iniciar Metro bundler
npm start

# Executar no Android
npm run android

# Executar no iOS (apenas macOS)
npm run ios

# Executar na web
npm run web
```

### Executar com Expo Go

1. Instale o Expo Go no seu dispositivo:
   - [Android - Google Play](https://play.google.com/store/apps/details?id=host.exp.exponent)
   - [iOS - App Store](https://apps.apple.com/app/expo-go/id982107779)

2. Execute:
```bash
npm start
```

3. Escaneie o QR code com:
   - Android: App Expo Go
   - iOS: Câmera nativa do iPhone

## Build de Produção

### Build com EAS (Recomendado)

#### Android APK

```bash
# Build de desenvolvimento (APK)
eas build --platform android --profile development

# Build de preview (APK)
eas build --platform android --profile preview

# Build de produção (AAB para Play Store)
eas build --platform android --profile production
```

#### iOS

```bash
# Build de desenvolvimento (Simulator)
eas build --platform ios --profile development

# Build de preview
eas build --platform ios --profile preview

# Build de produção (App Store)
eas build --platform ios --profile production
```

#### Ambas as plataformas

```bash
eas build --platform all --profile production
```

### Build Local

#### Android

```bash
# Build APK local
npx expo run:android --variant release

# Gerar APK assinado manualmente
cd android
./gradlew assembleRelease

# APK gerado em:
# android/app/build/outputs/apk/release/app-release.apk
```

#### iOS

```bash
# Build local (requer macOS)
npx expo run:ios --configuration Release
```

## Perfis de Build (eas.json)

### Development
- Build rápido para desenvolvimento
- Inclui ferramentas de debug
- Android: APK
- iOS: Simulator build

### Preview
- Build para testes internos
- Sem ferramentas de debug
- Android: APK
- iOS: Build para dispositivo real

### Production
- Build otimizado para produção
- Android: AAB (Android App Bundle) para Play Store
- iOS: Build para App Store

## Assinatura de Builds

### Android

Para builds de produção, você precisa de uma keystore:

```bash
# Gerar keystore
keytool -genkeypair -v -storetype PKCS12 \
  -keystore ia-personal-release.keystore \
  -alias ia-personal \
  -keyalg RSA \
  -keysize 2048 \
  -validity 10000

# EAS pode gerenciar isso automaticamente
eas credentials
```

### iOS

EAS gerencia certificados automaticamente, ou você pode fornecer os seus próprios:

```bash
# Configurar credenciais iOS
eas credentials
```

## Publicação

### Google Play Store

1. Build production:
```bash
eas build --platform android --profile production
```

2. Baixe o AAB gerado

3. Upload na Google Play Console:
   - Acesse [Google Play Console](https://play.google.com/console)
   - Crie um novo app ou selecione existente
   - Vá em "Produção" > "Criar nova versão"
   - Upload do AAB
   - Preencha as informações e publique

### Apple App Store

1. Build production:
```bash
eas build --platform ios --profile production
```

2. Submit automaticamente:
```bash
eas submit --platform ios
```

3. Ou manualmente via App Store Connect:
   - Acesse [App Store Connect](https://appstoreconnect.apple.com)
   - Crie um novo app
   - Upload do build via Transporter ou Xcode
   - Preencha as informações e submeta para review

## Updates Over-The-Air (OTA)

Com EAS Update, você pode enviar atualizações sem rebuild:

```bash
# Publicar update
eas update --branch production --message "Bug fixes"

# Publicar para canal específico
eas update --channel production --message "New features"
```

## Troubleshooting

### Erro de build Android

```bash
# Limpar cache
cd android
./gradlew clean

# Rebuild
cd ..
npm run android
```

### Erro de build iOS

```bash
# Limpar build
cd ios
rm -rf Pods Podfile.lock
pod install

# Rebuild
cd ..
npm run ios
```

### Metro bundler não inicia

```bash
# Limpar cache do Metro
npx expo start --clear
```

### Problemas com dependências

```bash
# Limpar node_modules e reinstalar
rm -rf node_modules
npm install
```

## Recursos Adicionais

- [Expo Documentation](https://docs.expo.dev/)
- [EAS Build Documentation](https://docs.expo.dev/build/introduction/)
- [EAS Submit Documentation](https://docs.expo.dev/submit/introduction/)
- [React Native Documentation](https://reactnative.dev/docs/getting-started)

## Suporte

Para problemas ou dúvidas:
- Abra uma issue no GitHub
- Consulte a documentação do Expo
- Entre em contato: [@kkborges](https://github.com/kkborges)
