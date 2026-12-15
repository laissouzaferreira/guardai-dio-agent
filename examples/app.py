"""Exemplo DIDÁTICO: consulta SQL parametrizada, sem servidor externo.

A consulta segura separa a entrada do usuário da estrutura SQL.
Não é um sistema completo de login. Autenticação real exige hash de senha
forte, controle de sessões, MFA conforme risco e outros controles.
"""
import sqlite3


def localizar_usuario(conn: sqlite3.Connection, nome: str):
    return conn.execute("SELECT id, nome FROM usuarios WHERE nome = ?", (nome,)).fetchone()


def demonstracao():
    with sqlite3.connect(":memory:") as conn:
        conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT NOT NULL)")
        conn.execute("INSERT INTO usuarios (nome) VALUES (?)", ("usuario_teste",))
        print(localizar_usuario(conn, "usuario_teste"))


if __name__ == "__main__":
    demonstracao()
