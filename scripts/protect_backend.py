#!/usr/bin/env python3
"""
Script para proteger código Python do backend
"""
import sys
import os
from pathlib import Path

# Adicionar backend ao path
backend_path = Path(__file__).parent.parent / 'backend'
sys.path.insert(0, str(backend_path))

from utils.code_protection import protect_project, CodeProtector, LicenseManager


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Protege código Python')
    parser.add_argument('--input', '-i', default='./backend',
                        help='Diretório de entrada')
    parser.add_argument('--output', '-o', default='./dist/backend',
                        help='Diretório de saída')
    parser.add_argument('--patterns', '-p', nargs='+', default=['*.py'],
                        help='Padrões de arquivos')
    parser.add_argument('--verify', '-v', action='store_true',
                        help='Verificar integridade após proteção')
    parser.add_argument('--generate-license', '-l', type=str,
                        help='Gerar licença para user_id')
    parser.add_argument('--license-days', type=int, default=365,
                        help='Dias de validade da licença')

    args = parser.parse_args()

    # Gerar licença se solicitado
    if args.generate_license:
        license_manager = LicenseManager(
            secret_key=os.getenv('LICENSE_SECRET_KEY', 'default-secret-key')
        )

        license_key = license_manager.generate_license(
            args.generate_license,
            args.license_days
        )

        print("=" * 70)
        print(f"License gerada para: {args.generate_license}")
        print(f"Válida por: {args.license_days} dias")
        print("=" * 70)
        print(f"\nLicense Key:\n{license_key}\n")
        print("=" * 70)

        return

    # Proteger projeto
    print("=" * 70)
    print("Protegendo código Python...")
    print("=" * 70)
    print(f"Input:  {args.input}")
    print(f"Output: {args.output}")
    print(f"Patterns: {args.patterns}")
    print("=" * 70)

    protect_project(
        directory=args.input,
        output_dir=args.output,
        patterns=args.patterns
    )

    # Verificar integridade
    if args.verify:
        print("\n" + "=" * 70)
        print("Verificando integridade...")
        print("=" * 70)

        protector = CodeProtector()
        result = protector.verify_integrity(args.output)

        print(f"Status: {result['status']}")
        print(f"Arquivos verificados: {result.get('verified', 0)}")

        if result.get('modified'):
            print(f"Arquivos modificados: {result['modified']}")

        if result.get('missing'):
            print(f"Arquivos faltantes: {result['missing']}")

        print("=" * 70)

    print("\n✅ Proteção concluída com sucesso!")


if __name__ == '__main__':
    main()
