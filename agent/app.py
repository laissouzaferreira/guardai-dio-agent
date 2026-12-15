import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing


_HASH_ALGORITHM = "pbkdf2_sha256"
_HASH_ITERATIONS = 600_000
_MIN_HASH_ITERATIONS = 600_000
_MAX_HASH_ITERATIONS = 1_000_000
_SALT_BYTES = 16
_DIGEST_BYTES = 32
_MAX_PASSWORD_LENGTH = 1024


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 adequado para persistir em usuarios.senha_hash."""
    if not isinstance(senha, str) or not senha or len(senha) > _MAX_PASSWORD_LENGTH:
        raise ValueError("Senha inválida.")

    salt = secrets.token_bytes(_SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _HASH_ITERATIONS, dklen=_DIGEST_BYTES
    )
    return f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}${salt.hex()}${digest.hex()}"


def _verificar_hash_senha(senha, hash_armazenado):
    """Valida hashes esperados e limita o custo informado pelo banco."""
    if not isinstance(senha, str) or len(senha) > _MAX_PASSWORD_LENGTH:
        return False
    if not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_texto, salt_hex, digest_hex = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        salt = bytes.fromhex(salt_hex)
        digest_esperado = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != _HASH_ALGORITHM
        or not _MIN_HASH_ITERATIONS <= iteracoes <= _MAX_HASH_ITERATIONS
        or len(salt) != _SALT_BYTES
        or len(digest_esperado) != _DIGEST_BYTES
    ):
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, iteracoes, dklen=_DIGEST_BYTES
    )
    return hmac.compare_digest(digest_calculado, digest_esperado)


def fazer_login(usuario, senha):
    """Autentica contra senha_hash; nunca compara senha em texto puro."""
    if not isinstance(usuario, str) or not usuario or len(usuario) > 256:
        return "Acesso negado!"

    try:
        with closing(sqlite3.connect("banco_de_dados.db", timeout=5)) as conexao:
            resultado = conexao.execute(
                "SELECT senha_hash FROM usuarios WHERE usuario = ? LIMIT 1",
                (usuario,),
            ).fetchone()
    except sqlite3.Error:
        # Não exponha detalhes internos do banco ao cliente.
        return "Acesso negado!"

    if resultado is None or not _verificar_hash_senha(senha, resultado[0]):
        return "Acesso negado!"
    return "Acesso permitido!"
