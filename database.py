import sqlite3
import bcrypt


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

    # Cria a senha do administrador usando bcrypt
    senha_admin = bcrypt.hashpw(
        "admin123".encode("utf-8"),
        bcrypt.gensalt()
    )

    # Cria a conta principal de administrador
    cursor.execute(
        """
        INSERT OR IGNORE INTO usuarios (usuario, senha, tipo)
        VALUES (?, ?, ?)
        """,
        (
         "admin",
         senha_admin.decode("utf-8"),
         "admin"
        ) 
    )

    conexao.commit()
    conexao.close()


def cadastrar_usuario(usuario, senha):
    conexao = sqlite3.connect("banco.db")

    cursor = conexao.cursor()

    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())

    try:
        cursor.execute(
            """
            INSERT INTO usuarios (usuario, senha)
            VALUES (?, ?)
            """,
            (usuario, senha_hash.decode("utf-8"))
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
        SELECT usuario, senha, tipo
        FROM usuarios
        WHERE usuario = ?
        """,
        (usuario,)
    )

    resultado = cursor.fetchone()

    conexao.close()

    if resultado:
        usuario_banco, senha_hash, tipo = resultado

        if bcrypt.checkpw(
            senha.encode("utf-8"),
            senha_hash.encode("utf-8")
        ):
            return usuario_banco, tipo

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

    senha_hash = bcrypt.hashpw(
        nova_senha.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            """
            UPDATE usuarios
            SET usuario = ?, senha = ?
            WHERE id = ? AND usuario != ?
            """,
            (
                novo_usuario,
                senha_hash.decode("utf-8"),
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
   