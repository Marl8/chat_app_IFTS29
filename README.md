## PFO Nº 1 Programación sobre Redes

El proyecto de PFO Nº1 para la materia Programación sobre Redes en marco de la Tecnicatura Superior en Desarrollo de Software impartida por el IFTS 29, el mismo consiste en un Chat entre un servidor y un cliente con una comunicación a través de un socket ejecutado por ``localhost`` en el`` puerto 5000``. Permite al cliente enviar mensajes que estos sean aceptados, procesados y respondidos por el servidor. A su vez se implementó una base de datos SQLite para la persistencia de datos, generados durante la comunicación.

### Ejecución del Proyecto

**1.** Inicializar en una terminar el servidor como módulo

```bash
python -m server.serverSocket
```
**2.** Inicializar el cliente

````bash
python client/client.py
````

