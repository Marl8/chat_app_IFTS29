from database.db import getConnection

def saveMessage(message):
    try:
        conn = getConnection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        """, (message.contenido, message.fecha_envio, message.ip_cliente[0]))

        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Error guardando mensaje: {e}")