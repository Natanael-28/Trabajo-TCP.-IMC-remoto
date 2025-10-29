Trabajo TCP - IMC remoto
========================

Autores:
- Josué Natanael Reyes Camargo
- Juan Carlos Maestre Herrera

Descripción:
Aplicación cliente-servidor que calcula el IMC de manera remota mediante sockets TCP.

Archivos:
- server.py : Servidor TCP
- client.py : Cliente TCP
- readme.txt : Explicación y uso

Ejecución:
1. En el servidor:
   python3 server.py --host  127.0.0.1 --port 5000

2. En el cliente:
   python3 client.py --server < 127.0.0.1> --port 5000

Esto hace que el cliente y el servidor se comuniquen por localhost (la misma máquina).
Funciona perfecto para pruebas locales.
