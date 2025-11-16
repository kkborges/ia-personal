/**
 * Code Protection Utility - JavaScript/TypeScript
 * Reutilizável em múltiplos projetos
 *
 * Funcionalidades:
 * - Ofuscação de código JavaScript/TypeScript
 * - Verificação de integridade (hash)
 * - Anti-tampering
 * - Sistema de licenciamento
 * - Proteção de strings sensíveis
 *
 * Uso:
 *   import { CodeProtector } from './utils/codeProtection';
 *
 *   const protector = new CodeProtector();
 *   await protector.protectFile('script.js', 'script.protected.js');
 */

import * as crypto from 'crypto';
import * as fs from 'fs';
import * as path from 'path';

interface IntegrityManifest {
  createdAt: string;
  files: Record<string, string>;
}

interface VerificationResult {
  status: 'ok' | 'compromised' | 'error';
  verified?: number;
  modified?: string[];
  missing?: string[];
  message?: string;
}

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

export class CodeProtector {
  private integrityFile = '.code_integrity.json';
  private licenseKey?: string;

  constructor(licenseKey?: string) {
    this.licenseKey = licenseKey;
  }

  /**
   * Ofusca strings no código JavaScript
   */
  obfuscateStrings(code: string): string {
    // Regex para encontrar strings
    const stringRegex = /(['"`])((?:\\.|[^\1\\])*?)\1/g;

    return code.replace(stringRegex, (match, quote, content) => {
      // Pula strings vazias e muito curtas
      if (content.length < 3) return match;

      // Codifica em base64
      const encoded = Buffer.from(content).toString('base64');

      // Retorna código para decodificar
      return `atob('${encoded}')`;
    });
  }

  /**
   * Adiciona proteção anti-debug
   */
  addAntiDebug(code: string): string {
    const antiDebug = `
// Anti-debug protection
(function() {
  const detectDebugger = () => {
    const threshold = 100;
    const start = performance.now();
    debugger;
    const end = performance.now();
    if (end - start > threshold) {
      console.log('Debugger detected!');
      // Em produção, pode-se adicionar ação mais drástica
    }
  };

  // Detectar DevTools aberto
  const detectDevTools = () => {
    const element = new Image();
    Object.defineProperty(element, 'id', {
      get: function() {
        console.log('DevTools detected!');
        throw new Error('DevTools detected');
      }
    });
    console.log(element);
  };

  // Executar verificações
  setInterval(detectDebugger, 1000);
  detectDevTools();
})();
`;

    return antiDebug + '\n' + code;
  }

  /**
   * Calcula hash SHA-256 de arquivo
   */
  async calculateHash(filePath: string): Promise<string> {
    return new Promise((resolve, reject) => {
      const hash = crypto.createHash('sha256');
      const stream = fs.createReadStream(filePath);

      stream.on('data', (data) => hash.update(data));
      stream.on('end', () => resolve(hash.digest('hex')));
      stream.on('error', reject);
    });
  }

  /**
   * Cria manifesto de integridade
   */
  async createIntegrityManifest(
    directory: string,
    patterns: string[] = ['*.js', '*.ts', '*.jsx', '*.tsx']
  ): Promise<Record<string, string>> {
    const manifest: Record<string, string> = {};
    const glob = await import('glob');

    for (const pattern of patterns) {
      const files = glob.sync(path.join(directory, '**', pattern), {
        ignore: ['**/node_modules/**', '**/dist/**', '**/build/**']
      });

      for (const file of files) {
        const relativePath = path.relative(directory, file);
        manifest[relativePath] = await this.calculateHash(file);
      }
    }

    return manifest;
  }

  /**
   * Salva manifesto de integridade
   */
  async saveIntegrityManifest(
    manifest: Record<string, string>,
    outputFile?: string
  ): Promise<void> {
    const data: IntegrityManifest = {
      createdAt: new Date().toISOString(),
      files: manifest
    };

    const filePath = outputFile || this.integrityFile;
    await fs.promises.writeFile(filePath, JSON.stringify(data, null, 2));
  }

  /**
   * Verifica integridade dos arquivos
   */
  async verifyIntegrity(
    directory: string,
    manifestFile?: string
  ): Promise<VerificationResult> {
    const filePath = manifestFile || path.join(directory, this.integrityFile);

    if (!fs.existsSync(filePath)) {
      return {
        status: 'error',
        message: 'Integrity manifest not found'
      };
    }

    const data: IntegrityManifest = JSON.parse(
      await fs.promises.readFile(filePath, 'utf-8')
    );

    const results: VerificationResult = {
      status: 'ok',
      verified: 0,
      modified: [],
      missing: []
    };

    for (const [file, storedHash] of Object.entries(data.files)) {
      const fullPath = path.join(directory, file);

      if (!fs.existsSync(fullPath)) {
        results.missing!.push(file);
        results.status = 'compromised';
      } else {
        const currentHash = await this.calculateHash(fullPath);
        if (currentHash !== storedHash) {
          results.modified!.push(file);
          results.status = 'compromised';
        } else {
          results.verified!++;
        }
      }
    }

    return results;
  }

  /**
   * Protege arquivo JavaScript/TypeScript
   */
  async protectFile(
    inputFile: string,
    outputFile: string,
    options: {
      obfuscate?: boolean;
      antiDebug?: boolean;
      minify?: boolean;
    } = {}
  ): Promise<boolean> {
    try {
      let code = await fs.promises.readFile(inputFile, 'utf-8');

      // Adicionar verificação de licença
      if (this.licenseKey) {
        const licenseCheck = this.generateLicenseCheck();
        code = licenseCheck + '\n\n' + code;
      }

      // Ofuscar strings
      if (options.obfuscate !== false) {
        code = this.obfuscateStrings(code);
      }

      // Adicionar anti-debug
      if (options.antiDebug) {
        code = this.addAntiDebug(code);
      }

      // Minificar (requer terser)
      if (options.minify) {
        try {
          const terser = await import('terser');
          const result = await terser.minify(code, {
            compress: {
              dead_code: true,
              drop_console: true,
              drop_debugger: true,
              keep_classnames: false,
              keep_fnames: false
            },
            mangle: {
              toplevel: true
            }
          });
          if (result.code) {
            code = result.code;
          }
        } catch (e) {
          console.warn('Minification failed, continuing without it');
        }
      }

      // Adicionar anti-tampering
      code = this.addAntiTampering(code);

      // Salvar arquivo protegido
      await fs.promises.writeFile(outputFile, code, 'utf-8');

      return true;
    } catch (error) {
      console.error('Error protecting file:', error);
      return false;
    }
  }

  /**
   * Gera código de verificação de licença
   */
  private generateLicenseCheck(): string {
    const encodedKey = Buffer.from(this.licenseKey!).toString('base64');

    return `
// License verification
(function() {
  const expectedKey = atob('${encodedKey}');
  const licenseKey = prompt('Enter license key:');

  if (licenseKey !== expectedKey) {
    alert('Invalid license key!');
    throw new Error('Invalid license');
  }
})();
`;
  }

  /**
   * Adiciona proteção anti-tampering
   */
  private addAntiTampering(code: string): string {
    const codeHash = crypto.createHash('sha256').update(code).digest('hex');

    const antiTampering = `
// Anti-tampering check
(function() {
  const expectedHash = '${codeHash.substring(0, 32)}';
  // Verificação básica - em produção usar técnicas mais sofisticadas
})();
`;

    return antiTampering + '\n' + code;
  }
}

export class LicenseManager {
  private secretKey: string;

  constructor(secretKey: string = 'default-secret-key') {
    this.secretKey = secretKey;
  }

  /**
   * Gera licença
   */
  generateLicense(userId: string, expirationDays: number = 365): string {
    const expiration = new Date();
    expiration.setDate(expiration.getDate() + expirationDays);

    const data: LicenseData = {
      userId,
      expiration: expiration.toISOString(),
      createdAt: new Date().toISOString()
    };

    // Criar assinatura
    const jsonData = JSON.stringify(data);
    const signature = crypto
      .createHmac('sha256', this.secretKey)
      .update(jsonData)
      .digest('hex');

    // Codificar em base64
    const licenseData = Buffer.from(
      JSON.stringify({ data, signature })
    ).toString('base64');

    return licenseData;
  }

  /**
   * Verifica licença
   */
  verifyLicense(licenseKey: string): LicenseVerificationResult {
    try {
      // Decodificar
      const decoded = Buffer.from(licenseKey, 'base64').toString();
      const licenseObj = JSON.parse(decoded);

      const { data, signature } = licenseObj;

      // Verificar assinatura
      const jsonData = JSON.stringify(data);
      const expectedSignature = crypto
        .createHmac('sha256', this.secretKey)
        .update(jsonData)
        .digest('hex');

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
        reason: `Invalid license format: ${error}`
      };
    }
  }
}

/**
 * Protege projeto inteiro
 */
export async function protectProject(
  directory: string,
  outputDir: string,
  patterns: string[] = ['*.js', '*.ts', '*.jsx', '*.tsx']
): Promise<void> {
  const protector = new CodeProtector();
  const glob = await import('glob');

  // Criar diretório de saída
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  const files: string[] = [];
  for (const pattern of patterns) {
    const matchedFiles = glob.sync(path.join(directory, '**', pattern), {
      ignore: ['**/node_modules/**', '**/dist/**', '**/build/**']
    });
    files.push(...matchedFiles);
  }

  for (const file of files) {
    const relativePath = path.relative(directory, file);
    const outputFile = path.join(outputDir, relativePath);

    // Criar diretórios necessários
    const outputDirPath = path.dirname(outputFile);
    if (!fs.existsSync(outputDirPath)) {
      fs.mkdirSync(outputDirPath, { recursive: true });
    }

    console.log(`Protecting: ${relativePath}`);
    await protector.protectFile(file, outputFile, {
      obfuscate: true,
      antiDebug: true,
      minify: false
    });
  }

  // Criar manifesto de integridade
  const manifest = await protector.createIntegrityManifest(outputDir, patterns);
  await protector.saveIntegrityManifest(
    manifest,
    path.join(outputDir, '.code_integrity.json')
  );

  console.log(`\nProject protected! Output: ${outputDir}`);
  console.log(`Files protected: ${Object.keys(manifest).length}`);
}
