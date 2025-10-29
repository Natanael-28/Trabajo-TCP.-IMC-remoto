#!/usr/bin/env python3
"""
client.py - Cliente TCP para IMC remoto
"""
import socket
import json
import argparse

def pedir_datos():
    sexo = input("Sexo (M/F/otro): ").strip()
    edad = input("Edad: ").strip()
    altura = float(input("Altura en metros (ej: 1.75): "))
    peso = float(input("Peso en kg: "))
    return {"sexo": sexo, "edad": edad, "altura": altura, "peso": peso}

def send_request(server_ip, port, datos):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((server_ip, port))
        payload = json.dumps(datos).encode('utf-8')
        s.sendall(len(payload).to_bytes(4, byteorder='big') + payload)
        header = s.recv(4)
        length = int.from_bytes(header, byteorder='big')
        data = s.recv(length)
        return json.loads(data.decode('utf-8'))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--server", required=True)
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    datos = pedir_datos()
    respuesta = send_request(args.server, args.port, datos)

    print("\n=== Resultado IMC (servidor) ===")
    print(f"IMC: {respuesta['imc']} | Categoría: {respuesta['categoria']}")
    print(respuesta['mensaje'])
    print("\nTabla de referencia:")
    for item in respuesta['tabla_referencia']:
        print(f" - {item['rango']}: {item['descripcion']}")
    print(f"\nFuente: {respuesta['fuente']}")
