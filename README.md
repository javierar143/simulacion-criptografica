# Simulación de escenarios criptográficos

Aplicación web desarrollada como parte de las Prácticas Profesionales Supervisadas (PPS). Permite comparar el volumen de comunicación asociado a tres escenarios criptográficos: clásico, post-cuántico e híbrido.

## ¿Qué representa la simulación?

La simulación estima, en bytes, el volumen de información intercambiado durante una sesión nueva entre dos nodos. En cada sesión se considera el establecimiento de una clave compartida, el cifrado de un mensaje y la incorporación de una firma digital.

El tamaño seleccionado para el mensaje representa únicamente el contenido que se desea transmitir (*payload*). A ese contenido se le suman los datos contabilizados para el establecimiento de claves, la firma digital y la sobrecarga del cifrado autenticado.

Se comparan los siguientes escenarios:

| Componente | Clásico | Post-cuántico | Híbrido |
|---|---|---|---|
| Establecimiento de claves | X25519 | ML-KEM-768 | X25519 + ML-KEM-768 |
| Firma digital | Ed25519 | ML-DSA-65 | Ed25519 + ML-DSA-65 |
| Cifrado del mensaje | AES-256-GCM | AES-256-GCM | AES-256-GCM |

La aplicación ofrece dos modalidades:

- **Individual:** ejecuta uno de los tres escenarios seleccionados.
- **Comparativa:** ejecuta los tres escenarios con el mismo tamaño de mensaje para facilitar la comparación.

Se pueden seleccionar tamaños predefinidos —1 KiB, 100 KiB y 1 MiB— o indicar un tamaño personalizado entre 1 y 1024 KiB.

## Resultados

El informe presenta, para cada escenario, los tamaños contabilizados para el intercambio de claves, la firma digital y la sobrecarga del cifrado. También muestra la sobrecarga total, el volumen total transmitido y el porcentaje de sobrecarga respecto del tamaño del mensaje. Se generan gráficos para comparar el volumen total y el porcentaje de sobrecarga.

## Alcance y consideraciones

Se trata de un **modelo cuantitativo de costos de comunicación**. No implementa los algoritmos criptográficos, no evalúa su seguridad matemática ni reproduce una red real. Los tamaños de los componentes se utilizan como parámetros del modelo para estimar el volumen intercambiado.

Cada ejecución representa una sesión nueva y un único mensaje autenticado. Se supone que las claves públicas de verificación y los certificados ya fueron provisionados, por lo que no se contabilizan en cada sesión. En cambio, sí se contabilizan los datos de negociación necesarios para establecer las claves de esa sesión. Tampoco se modelan latencia, tiempo de procesamiento, consumo de CPU, retransmisiones ni otros aspectos del comportamiento de una red real. Por lo tanto, los resultados permiten comparar la sobrecarga de comunicación bajo los supuestos definidos, pero no medir el rendimiento integral de una implementación.

## Requisitos

- Python 3.14.x (versión utilizada durante el desarrollo: 3.14.8).
- `pip`.
- Las dependencias especificadas en `requirements.txt`:
  - Flask 3.1.3
  - Jinja2 3.1.6
  - Matplotlib 3.11.2

Los comandos siguientes deben ejecutarse desde una terminal, ubicándose primero en la carpeta donde se clonó el repositorio.

## Instalación y ejecución en Windows (PowerShell)

1. Clonar el repositorio y entrar en la carpeta del proyecto:

   ```powershell
   git clone https://github.com/javierar143/simulacion-criptografica.git
   cd simulacion-criptografica
   ```

2. Comprobar que Python 3.14 está instalado:

   ```powershell
   py -3.14 --version
   ```

   Si el comando no está disponible, instalar Python 3.14 desde [Python.org](https://www.python.org/downloads/).

3. Crear el entorno virtual:

   ```powershell
   py -3.14 -m venv .venv
   ```

4. Activar el entorno virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Instalar las dependencias:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

6. Iniciar la aplicación:

   ```powershell
   python app.py
   ```

7. Abrir en el navegador:

   ```text
   http://127.0.0.1:5000
   ```

Para detener el servidor, presionar `Ctrl+C` en la terminal. Para desactivar el entorno virtual, ejecutar `deactivate`.

## Instalación y ejecución en Linux

1. Instalar Python 3.14 y `pip` mediante el gestor de paquetes de la distribución o siguiendo las instrucciones de [Python.org](https://www.python.org/downloads/). En algunas distribuciones, el módulo para crear entornos virtuales se instala por separado. En Debian o Ubuntu, si `venv` no está disponible, puede instalarse el paquete correspondiente a Python 3.14, por ejemplo `python3.14-venv`.

2. Comprobar la instalación:

   ```bash
   python3.14 --version
   ```

3. Clonar el repositorio y entrar en la carpeta del proyecto:

   ```bash
   git clone https://github.com/javierar143/simulacion-criptografica.git
   cd simulacion-criptografica
   ```

4. Crear el entorno virtual:

   ```bash
   python3.14 -m venv .venv
   ```

5. Activar el entorno virtual:

   ```bash
   source .venv/bin/activate
   ```

6. Instalar las dependencias:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

7. Iniciar la aplicación:

   ```bash
   python app.py
   ```

8. Abrir en el navegador:

   ```text
   http://127.0.0.1:5000
   ```

Para detener el servidor, presionar `Ctrl+C` en la terminal. Para desactivar el entorno virtual, ejecutar `deactivate`.

## Instalación y ejecución en macOS (Terminal)

1. Instalar Python 3.14. Se puede utilizar el instalador oficial de [Python.org para macOS](https://www.python.org/downloads/macos/) o Homebrew:

   ```bash
   brew install python@3.14
   ```

   Si Homebrew no está instalado, se puede optar por el instalador oficial de Python.org.

2. Comprobar la instalación:

   ```bash
   python3.14 --version
   ```

3. Clonar el repositorio y entrar en la carpeta del proyecto:

   ```bash
   git clone https://github.com/javierar143/simulacion-criptografica.git
   cd simulacion-criptografica
   ```

4. Crear el entorno virtual:

   ```bash
   python3.14 -m venv .venv
   ```

5. Activar el entorno virtual:

   ```bash
   source .venv/bin/activate
   ```

6. Instalar las dependencias:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

7. Iniciar la aplicación:

   ```bash
   python app.py
   ```

8. Abrir en el navegador:

   ```text
   http://127.0.0.1:5000
   ```

Para detener el servidor, presionar `Ctrl+C` en la terminal. Para desactivar el entorno virtual, ejecutar `deactivate`.

## Estructura principal

- `app.py`: punto de entrada de la aplicación Flask.
- `strategies/`: definición de los escenarios criptográficos.
- `services/`: ejecución de la simulación y generación del informe y los gráficos.
- `models/`: representación de los resultados.
- `templates/`: páginas HTML.
- `static/`: hojas de estilo, JavaScript y gráficos generados.
- `requirements.txt`: dependencias del proyecto.

---
