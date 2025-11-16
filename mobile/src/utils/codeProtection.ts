/**
 * Code Protection Utility - React Native
 * Versão simplificada para ambientes mobile
 *
 * Funcionalidades:
 * - Verificação de licença
 * - Anti-tampering runtime
 * - Proteção de dados sensíveis
 */

import { Platform } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';

interface LicenseData {
  userId: string;
  expiration: string;
  createdAt: string;
}

interface LicenseVerificationResult {
  valid: boolean;
  userId?: string;
  expiration?: string;
  reason?: string;
}

export class MobileLicenseManager {
  private static instance: MobileLicenseManager;
  private secretKey: string;
  private licenseKey: string | null = null;

  private constructor(secretKey: string = 'default-secret-key') {
    this.secretKey = secretKey;
  }

  static getInstance(secretKey?: string): MobileLicenseManager {
    if (!MobileLicenseManager.instance) {
      MobileLicenseManager.instance = new MobileLicenseManager(secretKey);
    }
    return MobileLicenseManager.instance;
  }

  /**
   * Salva licença localmente
   */
  async saveLicense(licenseKey: string): Promise<void> {
    this.licenseKey = licenseKey;
    await AsyncStorage.setItem('@license_key', licenseKey);
  }

  /**
   * Carrega licença salva
   */
  async loadLicense(): Promise<string | null> {
    if (this.licenseKey) return this.licenseKey;

    this.licenseKey = await AsyncStorage.getItem('@license_key');
    return this.licenseKey;
  }

  /**
   * Verifica licença
   */
  async verifyLicense(): Promise<LicenseVerificationResult> {
    try {
      const licenseKey = await this.loadLicense();

      if (!licenseKey) {
        return {
          valid: false,
          reason: 'No license found'
        };
      }

      // Decodificar (base64)
      const decoded = atob(licenseKey);
      const licenseObj = JSON.parse(decoded);

      const { data, signature } = licenseObj;

      // Verificar assinatura (simplificado para mobile)
      const expectedSignature = await this.createSignature(JSON.stringify(data));

      if (signature !== expectedSignature) {
        return {
          valid: false,
          reason: 'Invalid signature'
        };
      }

      // Verificar expiração
      const expiration = new Date(data.expiration);
      if (new Date() > expiration) {
        return {
          valid: false,
          reason: 'License expired'
        };
      }

      return {
        valid: true,
        userId: data.userId,
        expiration: data.expiration
      };
    } catch (error) {
      return {
        valid: false,
        reason: `Verification error: ${error}`
      };
    }
  }

  /**
   * Cria assinatura simples
   */
  private async createSignature(data: string): Promise<string> {
    // Implementação simplificada para React Native
    // Em produção, usar biblioteca de crypto nativa
    const combined = data + this.secretKey;
    let hash = 0;

    for (let i = 0; i < combined.length; i++) {
      const char = combined.charCodeAt(i);
      hash = ((hash << 5) - hash) + char;
      hash = hash & hash;
    }

    return hash.toString(16);
  }

  /**
   * Remove licença
   */
  async removeLicense(): Promise<void> {
    this.licenseKey = null;
    await AsyncStorage.removeItem('@license_key');
  }
}

/**
 * Proteção anti-tampering para React Native
 */
export class AntiTampering {
  private static checkInterval: NodeJS.Timeout | null = null;

  /**
   * Inicia verificações periódicas
   */
  static startMonitoring(onTamperDetected?: () => void): void {
    // Verificar se app foi modificado (apenas em produção)
    if (__DEV__) {
      console.log('Anti-tampering disabled in development mode');
      return;
    }

    this.checkInterval = setInterval(() => {
      const tampered = this.detectTampering();

      if (tampered && onTamperDetected) {
        onTamperDetected();
      }
    }, 60000); // Verificar a cada minuto
  }

  /**
   * Para monitoramento
   */
  static stopMonitoring(): void {
    if (this.checkInterval) {
      clearInterval(this.checkInterval);
      this.checkInterval = null;
    }
  }

  /**
   * Detecta tampering (versão simplificada)
   */
  private static detectTampering(): boolean {
    // Verificações básicas
    const checks = [
      this.checkDebugger(),
      this.checkJailbreak(),
      this.checkEmulator()
    ];

    return checks.some(check => check === true);
  }

  /**
   * Verifica se debugger está anexado
   */
  private static checkDebugger(): boolean {
    // Em React Native, verificar se está em modo debug
    return __DEV__;
  }

  /**
   * Verifica se dispositivo tem jailbreak/root
   */
  private static checkJailbreak(): boolean {
    if (Platform.OS === 'ios') {
      // Verificações básicas de jailbreak
      // Em produção, usar biblioteca especializada como react-native-device-info
      return false;
    } else if (Platform.OS === 'android') {
      // Verificações básicas de root
      return false;
    }
    return false;
  }

  /**
   * Verifica se está rodando em emulador
   */
  private static checkEmulator(): boolean {
    // Usar react-native-device-info em produção
    return false;
  }
}

/**
 * Criptografa dados sensíveis
 */
export class SecureStorage {
  /**
   * Salva dado criptografado
   */
  static async setSecureItem(key: string, value: string): Promise<void> {
    // Criptografia simples com base64 (em produção usar react-native-keychain)
    const encrypted = btoa(value);
    await AsyncStorage.setItem(`@secure_${key}`, encrypted);
  }

  /**
   * Recupera dado criptografado
   */
  static async getSecureItem(key: string): Promise<string | null> {
    const encrypted = await AsyncStorage.getItem(`@secure_${key}`);
    if (!encrypted) return null;

    try {
      return atob(encrypted);
    } catch {
      return null;
    }
  }

  /**
   * Remove dado seguro
   */
  static async removeSecureItem(key: string): Promise<void> {
    await AsyncStorage.removeItem(`@secure_${key}`);
  }
}

/**
 * Hook para verificação de licença
 */
export function useLicenseProtection() {
  const checkLicense = async (): Promise<boolean> => {
    const licenseManager = MobileLicenseManager.getInstance();
    const result = await licenseManager.verifyLicense();

    if (!result.valid) {
      console.error('License verification failed:', result.reason);
      return false;
    }

    return true;
  };

  return { checkLicense };
}
