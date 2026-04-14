# Configuración de la base de datos SQLite

import sqlite3

DB_NAME = "chat.db"

def getConnection():
    try:
        return sqlite3.connect(DB_NAME)
    except Exception as e:
        print(f"Error de conexión a la DB: {e}")
        raise # Nos aseguramos que el error sea lanzado

def init_db():
    conn = getConnection()
    cursor = conn.cursor()

    # Si la tabla no existe la crea
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mensajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contenido TEXT NOT NULL,
            fecha_envio TEXT NOT NULL,
            ip_cliente TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()
