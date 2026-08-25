import sqlite3


def criar_banco():
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            tipo TEXT NOT NULL DEFAULT 'usuario'
        )
    """)

    # Cria a conta principal de administrador
    cursor.execute(
        """
        INSERT OR IGNORE INTO usuarios (usuario, senha, tipo)
        VALUES (?, ?, ?)
        """,
        ("admin", "admin123", "admin")
    )

    conexao.commit()
    conexao.close()


def cadastrar_usuario(usuario, senha):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO usuarios (usuario, senha)
            VALUES (?, ?)
            """,
            (usuario, senha)
        )

        conexao.commit()

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conexao.close()


def verificar_login(usuario, senha):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT usuario, tipo
        FROM usuarios
        WHERE usuario = ? AND senha = ?
        """,
        (usuario, senha)
    )

    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        return resultado

    return None


def buscar_usuarios():
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT id, usuario, tipo
        FROM usuarios
        ORDER BY id
        """
    )

    usuarios = cursor.fetchall()

    conexao.close()

    return usuarios


def buscar_usuario_por_id(id_usuario):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    cursor.execute(
        """
        SELECT id, usuario, senha, tipo
        FROM usuarios
        WHERE id = ?
        """,
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    conexao.close()

    return usuario


def editar_usuario(id_usuario, novo_usuario, nova_senha):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    try:

        cursor.execute(
            """
            UPDATE usuarios
            SET usuario = ?, senha = ?
            WHERE id = ? AND usuario != ?
            """,
            (
                novo_usuario,
                nova_senha,
                id_usuario,
                "admin"
            )
        )

        conexao.commit()

        alterado = cursor.rowcount > 0

        return alterado

    except sqlite3.IntegrityError:

        return False

    finally:

        conexao.close()


def excluir_usuario(id_usuario):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    cursor.execute(
        """
        DELETE FROM usuarios
        WHERE id = ? AND usuario != ?
        """,
        (
            id_usuario,
            "admin"
        )
    )

    conexao.commit()

    excluido = cursor.rowcount > 0

    conexao.close()

    return excluido


if __name__ == "__main__":
    criar_banco()