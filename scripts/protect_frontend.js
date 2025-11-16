#!/usr/bin/env node
/**
 * Script para proteger código JavaScript/TypeScript do frontend
 */

const fs = require('fs');
const path = require('path');

// Importar utilitários (ajustar path conforme necessário)
const { protectProject, CodeProtector, LicenseManager } = require('../frontend/web/src/utils/codeProtection');

async function main() {
  const args = process.argv.slice(2);

  // Parser de argumentos simples
  const options = {
    input: './frontend/web/src',
    output: './dist/frontend',
    patterns: ['*.ts', '*.tsx', '*.js', '*.jsx'],
    verify: false,
    generateLicense: null,
    licenseDays: 365
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];

    switch (arg) {
      case '--input':
      case '-i':
        options.input = args[++i];
        break;
      case '--output':
      case '-o':
        options.output = args[++i];
        break;
      case '--patterns':
      case '-p':
        options.patterns = args[++i].split(',');
        break;
      case '--verify':
      case '-v':
        options.verify = true;
        break;
      case '--generate-license':
      case '-l':
        options.generateLicense = args[++i];
        break;
      case '--license-days':
        options.licenseDays = parseInt(args[++i]);
        break;
      case '--help':
      case '-h':
        printHelp();
        process.exit(0);
    }
  }

  // Gerar licença se solicitado
  if (options.generateLicense) {
    const licenseManager = new LicenseManager(
      process.env.LICENSE_SECRET_KEY || 'default-secret-key'
    );

    const licenseKey = licenseManager.generateLicense(
      options.generateLicense,
      options.licenseDays
    );

    console.log('='.repeat(70));
    console.log(`License gerada para: ${options.generateLicense}`);
    console.log(`Válida por: ${options.licenseDays} dias`);
    console.log('='.repeat(70));
    console.log(`\nLicense Key:\n${licenseKey}\n`);
    console.log('='.repeat(70));

    return;
  }

  // Proteger projeto
  console.log('='.repeat(70));
  console.log('Protegendo código JavaScript/TypeScript...');
  console.log('='.repeat(70));
  console.log(`Input:  ${options.input}`);
  console.log(`Output: ${options.output}`);
  console.log(`Patterns: ${options.patterns.join(', ')}`);
  console.log('='.repeat(70));

  await protectProject(
    options.input,
    options.output,
    options.patterns
  );

  // Verificar integridade
  if (options.verify) {
    console.log('\n' + '='.repeat(70));
    console.log('Verificando integridade...');
    console.log('='.repeat(70));

    const protector = new CodeProtector();
    const result = await protector.verifyIntegrity(options.output);

    console.log(`Status: ${result.status}`);
    console.log(`Arquivos verificados: ${result.verified || 0}`);

    if (result.modified && result.modified.length > 0) {
      console.log(`Arquivos modificados: ${result.modified.join(', ')}`);
    }

    if (result.missing && result.missing.length > 0) {
      console.log(`Arquivos faltantes: ${result.missing.join(', ')}`);
    }

    console.log('='.repeat(70));
  }

  console.log('\n✅ Proteção concluída com sucesso!');
}

function printHelp() {
  console.log(`
Uso: node protect_frontend.js [opções]

Opções:
  -i, --input <dir>          Diretório de entrada (padrão: ./frontend/web/src)
  -o, --output <dir>         Diretório de saída (padrão: ./dist/frontend)
  -p, --patterns <patterns>  Padrões de arquivos separados por vírgula
                             (padrão: *.ts,*.tsx,*.js,*.jsx)
  -v, --verify              Verificar integridade após proteção
  -l, --generate-license <user>  Gerar licença para usuário
  --license-days <days>     Dias de validade da licença (padrão: 365)
  -h, --help                Exibir esta ajuda

Exemplos:
  node protect_frontend.js
  node protect_frontend.js -i ./src -o ./dist -v
  node protect_frontend.js -l user@email.com --license-days 30
`);
}

// Executar se chamado diretamente
if (require.main === module) {
  main().catch(error => {
    console.error('Erro:', error);
    process.exit(1);
  });
}

module.exports = { main };
