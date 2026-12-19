# IMC remoto sobre TCP

Aplicación cliente-servidor en Python que calcula el índice de masa corporal de
forma remota. El cliente envía los datos del paciente por un socket TCP y el
servidor devuelve el IMC, su categoría y la tabla de referencia usada para
clasificarlo.

Trabajo del curso de Redes de Computadores, Universidad de Pamplona.

**Autores:** Josué Natanael Reyes Camargo · Juan Carlos Maestre Herrera

## Cómo funciona

El protocolo es JSON sobre TCP. El cliente abre la conexión, envía un objeto con
los datos y recibe la respuesta del servidor en el mismo formato.

```jsonc
// Petición
{ "peso": 70, "altura": 1.75, "sexo": "M", "edad": 22 }
```

```jsonc
// Respuesta
{
  "imc": 22.86,
  "categoria": "Normal",
  "formula": "IMC = peso (kg) / (altura (m))^2",
  "tabla_referencia": [ { "rango": "18.5 <= IMC < 24.9", "descripcion": "Normal" } ],
  "mensaje": "Para sexo: M, edad: 22. Resultado: IMC = 22.86 (Normal)."
}
```

El servidor atiende cada cliente en su propio hilo, así que varios pueden
consultar a la vez.

## Estructura

| Archivo | Qué es |
|---|---|
| `server.py` | Servidor TCP multihilo que calcula y clasifica el IMC |
| `client.py` | Cliente que arma la petición y muestra la respuesta |
| `imc_remoto.pcapng` | Captura de Wireshark del intercambio completo |

## Uso

Requiere Python 3; no usa dependencias externas.

Primero el servidor:

```bash
python3 server.py --host 127.0.0.1 --port 5000
```

Después el cliente, en otra terminal:

```bash
python3 client.py --server 127.0.0.1 --port 5000
```

Con `127.0.0.1` ambos corren en la misma máquina. Para probar entre equipos
distintos, el servidor escucha en `0.0.0.0` y el cliente apunta a su IP en la red.

## La captura de Wireshark

`imc_remoto.pcapng` registra una sesión completa: el saludo de tres vías, el
envío de la petición, la respuesta del servidor y el cierre de la conexión.
Fue el entregable que demuestra que la comunicación ocurre realmente sobre TCP
y no sobre una abstracción de más alto nivel.

Para verla, ábrala en Wireshark y filtre por `tcp.port == 5000`.
