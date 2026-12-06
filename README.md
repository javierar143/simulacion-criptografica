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

El informe presenta, para cada escenario, los tamaños contabilizados para el intercambio de claves, la firma digital y la sobrecarga del cifrado. También muestra la sobrecarga total, el volumen total transmitido y el porcentaje de sobrecarga respecto del tamaño del mensaje.

Se generan gráficos para comparar el volumen total transmitido y el porcentaje de sobrecarga.

## Alcance y consideraciones

Se trata de un **modelo cuantitativo de costos de comunicación**. Los tamaños de los componentes se utilizan como parámetros del modelo para estimar el volumen intercambiado.

Cada ejecución representa una sesión nueva y un único mensaje autenticado. Se supone que las claves públicas de verificación y los certificados ya fueron provisionados, por lo que no se contabilizan en cada sesión. En cambio, sí se contabilizan los datos de negociación necesarios para establecer las claves de esa sesión.

Tampoco se modelan latencia, tiempo de procesamiento, consumo de CPU, retransmisiones ni otros aspectos del comportamiento de una red real. Por lo tanto, los resultados permiten comparar la sobrecarga de comunicación bajo los supuestos definidos.

## Descarga y ejecución

La aplicación se distribuye mediante paquetes ejecutables para Windows y Linux, disponibles en la sección [Releases del repositorio](https://github.com/javierar143/simulacion-criptografica/releases).

Los paquetes incluyen la aplicación y sus dependencias. No es necesario instalar Python ni las bibliotecas utilizadas por el proyecto.

### Windows

1. Ingresar a la sección [Releases](https://github.com/javierar143/simulacion-criptografica/releases).
2. Descargar el archivo `SimulacionPPS-Windows.zip` correspondiente a la versión deseada.
3. Descomprimir el archivo ZIP en una carpeta local.
4. Ingresar a la carpeta descomprimida.
5. Ejecutar `SimulacionPPS.exe`.

La aplicación iniciará el servidor local y abrirá automáticamente el navegador.

### Linux

1. Ingresar a la sección [Releases](https://github.com/javierar143/simulacion-criptografica/releases).
2. Descargar el archivo `SimulacionPPS-Linux.tar.gz` correspondiente a la versión deseada.
3. Descomprimir el paquete:

   ```bash
   tar -xzf SimulacionPPS-Linux.tar.gz
   ```

4. Abrir una terminal en la carpeta descomprimida.
5. Dar permiso de ejecución al archivo:

   ```bash
   chmod +x SimulacionPPS
   ```

6. Ejecutar la aplicación:

   ```bash
   ./SimulacionPPS
   ```

La aplicación iniciará el servidor local y abrirá automáticamente el navegador.

### Acceso a la aplicación

En ambos sistemas operativos, la aplicación se ejecuta localmente y utiliza la siguiente dirección:

```text
http://127.0.0.1:5000
```

Para detener la aplicación, cerrar la ventana de la terminal donde se está ejecutando o presionar `Ctrl+C`.

## Ejecución desde el código fuente

También es posible clonar el repositorio y ejecutar la aplicación utilizando Python. Esta modalidad requiere instalar las dependencias del proyecto.

### Requisitos

- Python 3.14.x (versión utilizada durante el desarrollo: 3.14.8).
- `pip`.
- Las dependencias especificadas en `requirements.txt`:
  - Flask 3.1.3
  - Jinja2 3.1.6
  - Matplotlib 3.11.2

### Windows (PowerShell)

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
   python -m pip install -r requirements.txt
   ```

5. Iniciar la aplicación:

   ```powershell
   python app.py
   ```

### Linux y macOS (Terminal)

1. Instalar Python 3.14 y `pip` desde [Python.org](https://www.python.org/downloads/).

2. Clonar el repositorio y entrar en la carpeta del proyecto:

   ```bash
   git clone https://github.com/javierar143/simulacion-criptografica.git
   cd simulacion-criptografica
   ```

3. Crear el entorno virtual:

   ```bash
   python3.14 -m venv .venv
   ```

4. Activar el entorno virtual:

   ```bash
   source .venv/bin/activate
   ```

5. Instalar las dependencias:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

6. Iniciar la aplicación:

   ```bash
   python app.py
   ```

En ambos casos, abrir en el navegador:

```text
http://127.0.0.1:5000
```

Para detener el servidor, presionar `Ctrl+C`. Para desactivar el entorno virtual, ejecutar `deactivate`.

## Documentación

El documento técnico de la simulación se encuentra disponible en el repositorio:

[Documentación de la simulación criptográfica (PDF)](docs/documentacion_simulacion_criptografica.pdf)

## Estructura principal

- `app.py`: punto de entrada de la aplicación Flask.
- `launcher.py`: inicialización de la aplicación empaquetada y apertura del navegador.
- `strategies/`: definición de los escenarios criptográficos.
- `services/`: ejecución de la simulación y generación del informe y los gráficos.
- `models/`: representación de los resultados.
- `templates/`: páginas HTML.
- `static/`: hojas de estilo, JavaScript y recursos estáticos.
- `docs/`: documentación técnica de la simulación.
- `requirements.txt`: dependencias del proyecto.
- `.github/workflows/`: automatización de compilación y publicación de versiones mediante GitHub Actions.
