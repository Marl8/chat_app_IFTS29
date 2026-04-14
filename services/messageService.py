
from datetime import datetime
from entities.message import Message
from database.messageRepository import saveMessage

def processMessage(contenido, ip_cliente):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S") # Damos formato a la fecha

    mensaje = Message(
        contenido = contenido,
        fecha_envio = fecha,
        ip_cliente = ip_cliente
    )
    saveMessage(mensaje)
    print(f"Mensaje guardado: {contenido} desde {ip_cliente} a las {fecha}")
    return fecha, ip_cliente