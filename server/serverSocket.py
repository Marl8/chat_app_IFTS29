import socket

from server.connectionHandler import handleClient
from database.db import init_db

HOST = "localhost"
PORT = 5000

def start_server():
    # Inicializar base de datos
    init_db()

    try:
        # Configuración del socket TCP/IP
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Reutilizamos el puerto
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Bind al host y puerto
        server_socket.bind((HOST, PORT))

        # Escuchamos conexiones entrantes
        server_socket.listen(5)

        print(f"Servidor escuchando en {HOST}:{PORT}")

        while True:
            # Aceptamos la conexión de cliente y guardamos en variables el nuevo socket creado y la tupla con la ip y el puerto del cliente
            clientSocket, ClientAddress = server_socket.accept()
            print(f"Conexión desde {ClientAddress}")

            # Manejo del cliente
            handleClient(clientSocket, ClientAddress)

    except OSError as e: # Error externo al Python por la gestión del socket
        print(f"Error de socket: {e}")
    except Exception as e: # Sino lanzamos un error general
        print(f"Error general: {e}")


if __name__ == "__main__":
    start_server()

