import socket

HOST = "localhost"
PORT = 5000

def startClient():
    try:
        # Crear socket cliente
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Conectarse al servidor
        client_socket.connect((HOST, PORT))

        print("Conectado al servidor. Ingrese 'exito' para terminar.")

        while True:
            mensaje = input("Mensaje: ")
            
            if mensaje.lower() == "exito":
                break
            
            # Enviar mensaje
            client_socket.send(mensaje.encode())

            # Recibir respuesta
            response = client_socket.recv(1024).decode()
            print(f"Servidor: {response}")

        client_socket.close()

    except Exception as e:
        print(f"Error en cliente: {e}")

if __name__ == "__main__":
    startClient()