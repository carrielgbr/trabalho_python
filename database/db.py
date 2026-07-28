import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'realm.db')

def conectar():
    return sqlite3.connect(DB_PATH)

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

def hash_senha(senha):
    return hashlib.sha256(senha.encode()).hexdigest()

def criar_admin():
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute('''
            INSERT INTO usuarios (username, password)
            VALUES (?, ?)
        ''', ('admin', hash_senha('root')))
        conn.commit()
        print("Admin criado com sucesso!")
    except sqlite3.IntegrityError:
        pass  # admin já existe
    finally:
        conn.close()

def verificar_login(username, password):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT * FROM usuarios
        WHERE username = ? AND password = ?
    ''', (username, hash_senha(password)))

    usuario = cursor.fetchone()
    conn.close()
    return usuario is not None

# inicializa o banco
criar_tabelas()
criar_admin()
