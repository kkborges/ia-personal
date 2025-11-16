#!/usr/bin/env python3
"""
Script para verificar integridade de código protegido
"""
import sys
import json
from pathlib import Path
from datetime import datetime

# Adicionar backend ao path
backend_path = Path(__file__).parent.parent / 'backend'
sys.path.insert(0, str(backend_path))

from utils.code_protection import CodeProtector


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Verifica integridade do código')
    parser.add_argument('directory', help='Diretório a verificar')
    parser.add_argument('--manifest', '-m', help='Arquivo de manifesto customizado')
    parser.add_argument('--json', '-j', action='store_true',
                        help='Saída em formato JSON')
    parser.add_argument('--alert', '-a', action='store_true',
                        help='Retornar erro se integridade comprometida')

    args = parser.parse_args()

    protector = CodeProtector()

    # Verificar integridade
    result = protector.verify_integrity(
        directory=args.directory,
        manifest_file=args.manifest
    )

    # Adicionar timestamp
    result['checked_at'] = datetime.utcnow().isoformat()

    # Saída JSON
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        # Saída formatada
        print("=" * 70)
        print("VERIFICAÇÃO DE INTEGRIDADE")
        print("=" * 70)
        print(f"Diretório: {args.directory}")
        print(f"Verificado em: {result['checked_at']}")
        print("=" * 70)
        print(f"Status: {result['status'].upper()}")
        print(f"Arquivos verificados: {result.get('verified', 0)}")

        if result.get('modified'):
            print(f"\n⚠️  Arquivos MODIFICADOS ({len(result['modified'])}):")
            for file in result['modified']:
                print(f"  - {file}")

        if result.get('missing'):
            print(f"\n❌ Arquivos FALTANTES ({len(result['missing'])}):")
            for file in result['missing']:
                print(f"  - {file}")

        print("=" * 70)

        if result['status'] == 'ok':
            print("✅ Integridade OK!")
        else:
            print("🚨 INTEGRIDADE COMPROMETIDA!")

        print("=" * 70)

    # Retornar erro se solicitado e comprometido
    if args.alert and result['status'] != 'ok':
        sys.exit(1)


if __name__ == '__main__':
    main()
