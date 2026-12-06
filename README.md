# Simulación de escenarios criptográficos

Aplicación web desarrollada como parte de las Prácticas Profesionales Supervisadas (PPS). Permite comparar el volumen de comunicación asociado a distintos escenarios criptográficos: clásico, post-cuántico e híbrido.

## ¿Qué representa la simulación?

La simulación estima, en bytes, el volumen de información intercambiado durante una sesión nueva entre dos nodos en la que se establece una clave compartida, se cifra un mensaje y se incorpora una firma digital.

El tamaño seleccionado para el mensaje representa únicamente el contenido que se desea transmitir (*payload*). A ese contenido se le suman los datos necesarios para el establecimiento de claves, la firma digital y la sobrecarga del cifrado autenticado.

Se comparan los siguientes escenarios:

| Componente | Clásico | Post-cuántico | Híbrido |
|---|---|---|---|
| Establecimiento de claves | X25519 | ML-KEM-768 | X25519 + ML-KEM-768 |
| Firma digital | Ed25519 | ML-DSA-65 | Ed25519 + ML-DSA-65 |
| Cifrado del mensaje | AES-256-GCM | AES-256-GCM | AES-256-GCM |

La aplicación ofrece dos modalidades:

- **Individual:** ejecuta uno de los tres escenarios.
- **Comparativa:** ejecuta los tres escenarios con el mismo tamaño de mensaje para facilitar la comparación.

Se pueden seleccionar tamaños predefinidos —1 KiB, 100 KiB y 1 MiB— o indicar un tamaño personalizado entre 1 y 1024 KiB.

## Resultados

El informe presenta, para cada escenario, los tamaños contabilizados para el intercambio de claves, la firma digital y la sobrecarga del cifrado; además, muestra la sobrecarga total, el volumen total transmitido y el porcentaje de sobrecarga respecto del tamaño del mensaje. También genera gráficos para comparar el volumen total y el porcentaje de sobrecarga.

## Alcance y consideraciones

Se trata de un **modelo cuantitativo de costos de comunicación**, no de una implementación de los algoritmos criptográficos ni de una prueba de seguridad. Los tamaños de los componentes se utilizan como parámetros del modelo para estimar el volumen intercambiado.

Cada ejecución representa una sesión nueva y un único mensaje autenticado. Se supone que las claves públicas de verificación y los certificados ya fueron provisionados, por lo que no se contabilizan en cada sesión. En cambio, sí se contabilizan los datos de negociación necesarios para establecer las claves de esa sesión. Tampoco se modelan latencia, tiempo de procesamiento, consumo de CPU, retransmisiones ni el comportamiento de una red real. Por lo tanto, los resultados permiten comparar la sobrecarga de comunicación bajo los supuestos definidos, pero no medir el rendimiento integral de una implementación.

## Requisitos

- Python 3.14 (versión utilizada durante el desarrollo: 3.14.8).
- `pip`.
- Las dependencias indicadas en `requirements.txt`:
  - Flask 3.1.3
  - Jinja2 3.1.6
  - Matplotlib 3.11.2

## Instalación y ejecución en Windows (PowerShell)

1. Clonar el repositorio y entrar en la carpeta del proyecto:

   ```powershell
   git clone https://github.com/javierar143/simulacion-criptografica.git
   cd simulacion-criptografica
   ```

2. Crear el entorno virtual:

   ```powershell
   py -3.14 -m venv .venv
   ```

3. Activar el entorno virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Instalar las dependencias:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Iniciar la aplicación:

   ```powershell
   python app.py
   ```

6. Abrir en el navegador la dirección:

   ```text
   http://127.0.0.1:5000
   ```

Para detener el servidor, presionar `Ctrl+C` en la terminal. Para desactivar el entorno virtual, ejecutar:

```powershell
deactivate
```

## Estructura principal

- `app.py`: punto de entrada de la aplicación Flask.
- `strategies/`: definición de los escenarios criptográficos.
- `services/`: ejecución de la simulación y generación del informe y los gráficos.
- `models/`: representación de los resultados.
- `templates/`: páginas HTML.
- `static/`: hojas de estilo, JavaScript y gráficos generados.
- `requirements.txt`: dependencias del proyecto.
