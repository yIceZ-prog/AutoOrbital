import sqlite3

DB_NAME = "credentials.db"


def criar_tabela():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS credentials (
            id INTEGER PRIMARY KEY,
            cpf TEXT NOT NULL,
            senha TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_credentials(cpf, senha):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM credentials")
    cursor.execute(
        "INSERT INTO credentials (cpf, senha) VALUES (?, ?)",
        (cpf, senha)
    )

    conn.commit()
    conn.close()


def obter_dados():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT cpf, senha FROM credentials LIMIT 1")
    dados = cursor.fetchone()

    conn.close()
    return dados


def deletar_dados():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM credentials")

    conn.commit()
    conn.close()