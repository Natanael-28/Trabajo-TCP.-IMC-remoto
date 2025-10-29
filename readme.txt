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
   python3 server.py --host 0.0.0.0 --port 5000

2. En el cliente:
   python3 client.py --server <IP_DEL_SERVIDOR> --port 5000
