#!/usr/bin/env python3
"""
server.py - Servidor TCP para cálculo remoto de IMC (Índice de Masa Corporal)
"""
import socket
import threading
import json
import argparse
import traceback

def calcular_imc(peso, altura):
    if altura <= 0:
        raise ValueError("Altura debe ser > 0")
    return peso / (altura * altura)

def categoria_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 24.9:
        return "Normal"
    elif imc < 29.9:
        return "Sobrepeso"
    else:
        return "Obesidad"

def crear_respuesta(datos):
    peso = float(datos.get("peso"))
    altura = float(datos.get("altura"))
    sexo = datos.get("sexo", "no especificado")
    edad = datos.get("edad", "no especificada")
    imc = calcular_imc(peso, altura)
    cat = categoria_imc(imc)
    return {
        "imc": round(imc, 2),
        "categoria": cat,
        "formula": "IMC = peso (kg) / (altura (m))^2",
        "tabla_referencia": [
            {"rango": "IMC < 18.5", "descripcion": "Bajo peso"},
            {"rango": "18.5 <= IMC < 24.9", "descripcion": "Normal"},
            {"rango": "25.0 <= IMC < 29.9", "descripcion": "Sobrepeso"},
            {"rango": "IMC >= 30.0", "descripcion": "Obesidad"}
        ],
        "mensaje": f"Para sexo: {sexo}, edad: {edad}. Resultado: IMC = {round(imc,2)} ({cat}).",
        "fuente": "https://www.tuasaude.com/es/imc/"
    }

def handle_client(conn, addr):
    try:
        print(f"[+] Conexión entrante: {addr}")
        header = conn.recv(4)
        if not header or len(header) < 4:
            return
        length = int.from_bytes(header, byteorder='big')
        payload = conn.recv(length)
        datos = json.loads(payload.decode('utf-8'))
        respuesta = crear_respuesta(datos)
        respuesta_bytes = json.dumps(respuesta, ensure_ascii=False).encode('utf-8')
        conn.sendall(len(respuesta_bytes).to_bytes(4, byteorder='big') + respuesta_bytes)
        print(f"[+] IMC enviado a {addr}: {respuesta['imc']} ({respuesta['categoria']})")
    except Exception as e:
        print("Error:", e)
        traceback.print_exc()
    finally:
        conn.close()

def start_server(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(5)
    print(f"[+] Servidor escuchando en {host}:{port}")
    try:
        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\n[!] Servidor detenido.")
    finally:
        s.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()
    start_server(args.host, args.port)
