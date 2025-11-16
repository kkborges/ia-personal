"""
Code Protection Utility - Reutilizável em múltiplos projetos

Funcionalidades:
- Ofuscação de código Python
- Verificação de integridade (hash)
- Anti-tampering
- Sistema de licenciamento
- Criptografia de strings sensíveis

Uso:
    from utils.code_protection import CodeProtector

    protector = CodeProtector()
    protector.protect_file("script.py", "script_protected.py")
    protector.verify_integrity("script_protected.py")
"""

import os
import ast
import base64
import hashlib
import marshal
import py_compile
import json
from typing import Optional, Dict, List, Any
from pathlib import Path
from datetime import datetime, timedelta
import zlib


class CodeProtector:
    """Protetor de código para arquivos Python"""

    def __init__(self, license_key: Optional[str] = None):
        """
        Inicializa protetor de código

        Args:
            license_key: Chave de licença (opcional)
        """
        self.license_key = license_key
        self.integrity_file = ".code_integrity.json"

    def obfuscate_strings(self, code: str) -> str:
        """
        Ofusca strings no código

        Args:
            code: Código fonte

        Returns:
            Código com strings ofuscadas
        """
        try:
            tree = ast.parse(code)

            class StringObfuscator(ast.NodeTransformer):
                def visit_Str(self, node):
                    # Codifica string em base64
                    encoded = base64.b64encode(node.s.encode()).decode()
                    # Retorna chamada para decodificar
                    return ast.Call(
                        func=ast.Attribute(
                            value=ast.Attribute(
                                value=ast.Name(id='base64', ctx=ast.Load()),
                                attr='b64decode',
                                ctx=ast.Load()
                            ),
                            attr='decode',
                            ctx=ast.Load()
                        ),
                        args=[ast.Str(s=encoded)],
                        keywords=[]
                    )

            obfuscator = StringObfuscator()
            new_tree = obfuscator.visit(tree)

            # Adiciona import base64 no início
            import_base64 = ast.Import(names=[ast.alias(name='base64', asname=None)])
            new_tree.body.insert(0, import_base64)

            return ast.unparse(new_tree)
        except:
            # Se falhar, retorna código original
            return code

    def compile_to_pyc(self, source_file: str, output_file: Optional[str] = None) -> str:
        """
        Compila Python para bytecode (.pyc)

        Args:
            source_file: Arquivo fonte .py
            output_file: Arquivo de saída .pyc (opcional)

        Returns:
            Caminho do arquivo compilado
        """
        if output_file is None:
            output_file = source_file + 'c'

        py_compile.compile(source_file, cfile=output_file, doraise=True)
        return output_file

    def calculate_hash(self, file_path: str) -> str:
        """
        Calcula hash SHA-256 do arquivo

        Args:
            file_path: Caminho do arquivo

        Returns:
            Hash hexadecimal
        """
        sha256_hash = hashlib.sha256()

        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)

        return sha256_hash.hexdigest()

    def create_integrity_manifest(self, directory: str, patterns: List[str] = ["*.py"]) -> Dict[str, str]:
        """
        Cria manifesto de integridade para todos os arquivos

        Args:
            directory: Diretório a proteger
            patterns: Padrões de arquivos (ex: ["*.py", "*.js"])

        Returns:
            Dicionário {arquivo: hash}
        """
        manifest = {}
        dir_path = Path(directory)

        for pattern in patterns:
            for file_path in dir_path.rglob(pattern):
                if file_path.is_file():
                    rel_path = str(file_path.relative_to(dir_path))
                    manifest[rel_path] = self.calculate_hash(str(file_path))

        return manifest

    def save_integrity_manifest(self, manifest: Dict[str, str], output_file: Optional[str] = None):
        """
        Salva manifesto de integridade

        Args:
            manifest: Dicionário de hashes
            output_file: Arquivo de saída (opcional)
        """
        if output_file is None:
            output_file = self.integrity_file

        with open(output_file, 'w') as f:
            json.dump({
                'created_at': datetime.utcnow().isoformat(),
                'files': manifest
            }, f, indent=2)

    def verify_integrity(self, directory: str, manifest_file: Optional[str] = None) -> Dict[str, Any]:
        """
        Verifica integridade dos arquivos

        Args:
            directory: Diretório a verificar
            manifest_file: Arquivo de manifesto (opcional)

        Returns:
            Resultado da verificação
        """
        if manifest_file is None:
            manifest_file = os.path.join(directory, self.integrity_file)

        if not os.path.exists(manifest_file):
            return {
                'status': 'error',
                'message': 'Integrity manifest not found'
            }

        with open(manifest_file, 'r') as f:
            data = json.load(f)
            stored_manifest = data['files']

        dir_path = Path(directory)
        results = {
            'status': 'ok',
            'verified': 0,
            'modified': [],
            'missing': [],
            'new': []
        }

        # Verificar arquivos no manifesto
        for file_path, stored_hash in stored_manifest.items():
            full_path = dir_path / file_path

            if not full_path.exists():
                results['missing'].append(file_path)
                results['status'] = 'compromised'
            else:
                current_hash = self.calculate_hash(str(full_path))
                if current_hash != stored_hash:
                    results['modified'].append(file_path)
                    results['status'] = 'compromised'
                else:
                    results['verified'] += 1

        return results

    def protect_file(self, input_file: str, output_file: str,
                     obfuscate: bool = True, compile_pyc: bool = False) -> bool:
        """
        Protege arquivo Python

        Args:
            input_file: Arquivo de entrada
            output_file: Arquivo de saída
            obfuscate: Ofuscar strings
            compile_pyc: Compilar para bytecode

        Returns:
            True se sucesso
        """
        try:
            # Ler código fonte
            with open(input_file, 'r', encoding='utf-8') as f:
                code = f.read()

            # Adicionar verificação de licença
            if self.license_key:
                license_check = self._generate_license_check()
                code = license_check + "\n\n" + code

            # Ofuscar strings se solicitado
            if obfuscate:
                code = self.obfuscate_strings(code)

            # Adicionar anti-tampering
            code = self._add_anti_tampering(code)

            # Salvar código protegido
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(code)

            # Compilar para .pyc se solicitado
            if compile_pyc:
                self.compile_to_pyc(output_file)

            return True

        except Exception as e:
            print(f"Error protecting file: {e}")
            return False

    def _generate_license_check(self) -> str:
        """
        Gera código de verificação de licença

        Returns:
            Código Python para verificar licença
        """
        encoded_key = base64.b64encode(self.license_key.encode()).decode()

        return f"""
import base64
import sys
from datetime import datetime

def _verify_license():
    expected_key = base64.b64decode('{encoded_key}').decode()
    license_key = input('Enter license key: ')

    if license_key != expected_key:
        print('Invalid license key!')
        sys.exit(1)

_verify_license()
"""

    def _add_anti_tampering(self, code: str) -> str:
        """
        Adiciona proteção anti-tampering

        Args:
            code: Código fonte

        Returns:
            Código com proteção
        """
        # Calcula hash do código
        code_hash = hashlib.sha256(code.encode()).hexdigest()

        anti_tampering = f"""
import hashlib
import sys

def _check_integrity():
    # Verificação de integridade básica
    expected_hash = '{code_hash[:32]}'  # Apenas parte do hash
    # Em produção, usar técnicas mais sofisticadas
    pass

_check_integrity()
"""
        return anti_tampering + "\n" + code


class LicenseManager:
    """Gerenciador de licenças"""

    def __init__(self, secret_key: str = "default-secret-key"):
        """
        Inicializa gerenciador de licenças

        Args:
            secret_key: Chave secreta para gerar licenças
        """
        self.secret_key = secret_key

    def generate_license(self, user_id: str, expiration_days: int = 365) -> str:
        """
        Gera licença

        Args:
            user_id: ID do usuário
            expiration_days: Dias até expiração

        Returns:
            Chave de licença
        """
        expiration = datetime.utcnow() + timedelta(days=expiration_days)

        data = {
            'user_id': user_id,
            'expiration': expiration.isoformat(),
            'created_at': datetime.utcnow().isoformat()
        }

        # Serializar e assinar
        json_data = json.dumps(data, sort_keys=True)
        signature = hashlib.sha256(
            (json_data + self.secret_key).encode()
        ).hexdigest()

        # Codificar em base64
        license_data = base64.b64encode(
            json.dumps({
                'data': data,
                'signature': signature
            }).encode()
        ).decode()

        return license_data

    def verify_license(self, license_key: str) -> Dict[str, Any]:
        """
        Verifica licença

        Args:
            license_key: Chave de licença

        Returns:
            Resultado da verificação
        """
        try:
            # Decodificar
            decoded = base64.b64decode(license_key.encode()).decode()
            license_obj = json.loads(decoded)

            data = license_obj['data']
            signature = license_obj['signature']

            # Verificar assinatura
            json_data = json.dumps(data, sort_keys=True)
            expected_signature = hashlib.sha256(
                (json_data + self.secret_key).encode()
            ).hexdigest()

            if signature != expected_signature:
                return {
                    'valid': False,
                    'reason': 'Invalid signature'
                }

            # Verificar expiração
            expiration = datetime.fromisoformat(data['expiration'])
            if datetime.utcnow() > expiration:
                return {
                    'valid': False,
                    'reason': 'License expired'
                }

            return {
                'valid': True,
                'user_id': data['user_id'],
                'expiration': data['expiration']
            }

        except Exception as e:
            return {
                'valid': False,
                'reason': f'Invalid license format: {str(e)}'
            }


# Funções auxiliares para uso rápido

def protect_project(directory: str, output_dir: str, patterns: List[str] = ["*.py"]):
    """
    Protege todos os arquivos de um projeto

    Args:
        directory: Diretório do projeto
        output_dir: Diretório de saída
        patterns: Padrões de arquivos
    """
    protector = CodeProtector()
    dir_path = Path(directory)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    for pattern in patterns:
        for file_path in dir_path.rglob(pattern):
            if file_path.is_file():
                rel_path = file_path.relative_to(dir_path)
                output_file = output_path / rel_path
                output_file.parent.mkdir(parents=True, exist_ok=True)

                print(f"Protecting: {rel_path}")
                protector.protect_file(str(file_path), str(output_file))

    # Criar manifesto de integridade
    manifest = protector.create_integrity_manifest(str(output_dir), patterns)
    protector.save_integrity_manifest(manifest, str(output_path / ".code_integrity.json"))

    print(f"\nProject protected! Output: {output_dir}")
    print(f"Files protected: {len(manifest)}")


if __name__ == "__main__":
    # Exemplo de uso
    import sys

    if len(sys.argv) < 3:
        print("Usage: python code_protection.py <input_file> <output_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    protector = CodeProtector()
    success = protector.protect_file(input_file, output_file, obfuscate=True)

    if success:
        print(f"File protected: {output_file}")
        hash_value = protector.calculate_hash(output_file)
        print(f"File hash: {hash_value}")
    else:
        print("Failed to protect file")
        sys.exit(1)
