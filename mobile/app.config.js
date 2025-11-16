/**
 * Expo app configuration (JS version for dynamic values)
 * Permite usar variáveis de ambiente
 */

export default {
  expo: {
    name: "IA Personal",
    slug: "ia-personal",
    version: "1.0.0",
    orientation: "portrait",
    icon: "./assets/icon.png",
    userInterfaceStyle: "dark",
    splash: {
      image: "./assets/splash.png",
      resizeMode: "contain",
      backgroundColor: "#0f172a"
    },
    assetBundlePatterns: [
      "**/*"
    ],
    ios: {
      supportsTablet: true,
      bundleIdentifier: "com.kkborges.iapersonal",
      infoPlist: {
        NSMicrophoneUsageDescription: "IA Personal precisa de acesso ao microfone para reconhecimento de voz.",
        NSSpeechRecognitionUsageDescription: "IA Personal usa reconhecimento de voz para processar seus comandos.",
        UIBackgroundModes: ["audio", "fetch"]
      }
    },
    android: {
      adaptiveIcon: {
        foregroundImage: "./assets/adaptive-icon.png",
        backgroundColor: "#0f172a"
      },
      package: "com.kkborges.iapersonal",
      permissions: [
        "android.permission.RECORD_AUDIO",
        "android.permission.INTERNET",
        "android.permission.ACCESS_NETWORK_STATE",
        "android.permission.WAKE_LOCK",
        "android.permission.FOREGROUND_SERVICE"
      ],
      versionCode: 1
    },
    web: {
      favicon: "./assets/favicon.png"
    },
    plugins: [
      [
        "expo-av",
        {
          microphonePermission: "Permitir que IA Personal acesse o microfone para reconhecimento de voz."
        }
      ],
      [
        "expo-notifications",
        {
          icon: "./assets/notification-icon.png",
          color: "#0f172a",
          sounds: ["./assets/notification-sound.wav"]
        }
      ]
    ],
    extra: {
      apiUrl: process.env.EXPO_PUBLIC_API_URL || "http://localhost:8000",
      wsUrl: process.env.EXPO_PUBLIC_WS_URL || "ws://localhost:8000/ws",
      environment: process.env.ENVIRONMENT || "development",
      eas: {
        projectId: "your-project-id-here"
      }
    },
    updates: {
      fallbackToCacheTimeout: 0,
      url: "https://u.expo.dev/your-project-id"
    },
    runtimeVersion: {
      policy: "sdkVersion"
    }
  }
};
