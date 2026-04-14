# Clase Message

class Message:
    def __init__(self, contenido, fecha_envio, ip_cliente, id=None):
        self.id = id
        self.contenido = contenido
        self.fecha_envio = fecha_envio
        self.ip_cliente = ip_cliente