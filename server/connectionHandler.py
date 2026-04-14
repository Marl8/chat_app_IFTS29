# Manejador de la conexión entre cliente y el servidor

from services.messageService import processMessage

def handleClient(clientSocket, ClientAddress):
    try:
        while True:
            # Recibimos el mensaje
            data = clientSocket.recv(1024).decode()
            if not data or data.lower() == "exito":
                break

            # Procesamos mensaje
            timestamp, ip_cliente = processMessage(data, ClientAddress)

            # Respuesta al cliente
            response = f"Mensaje recibido: {timestamp} desde {ip_cliente}"
            clientSocket.send(response.encode())

    except Exception as e:
        print(f"Error manejando el cliente {ClientAddress}: {e}")
    finally:
        clientSocket.close()  