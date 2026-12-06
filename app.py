
from flask import Flask, render_template, request, send_from_directory

from services.simulation import SimulationService
from services.report import ReportService


import sys
from pathlib import Path

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)

simulation_service = SimulationService()
report_service = ReportService()

@app.route("/charts/<path:filename>")
def serve_chart(filename):
    return send_from_directory(
        report_service.CHARTS_DIR,
        filename,
    )


MESSAGE_SIZES = {
    "small": {"label": "Pequeño (1 KiB)", "bytes": 1024},
    "medium": {"label": "Mediano (100 KiB)", "bytes": 102400},
    "large": {"label": "Grande (1 MiB)", "bytes": 1048576},
}

SCENARIOS = {
    "classical": "Clásico",
    "post_quantum": "Post-cuántico",
    "hybrid": "Híbrido",
}


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "GET":
        return render_template(
            "index.html",
            message_sizes=MESSAGE_SIZES,
            scenarios=SCENARIOS,
        )

    mode = request.form.get("mode")
    size_option = request.form.get("message_size")
    scenario = request.form.get("scenario")

    try:
        # Determinar el tamaño del mensaje
        if size_option == "custom":
            custom_size = request.form.get(
                "custom_message_size", ""
            ).strip()

            try:
                custom_size_kib = int(custom_size)
            except (TypeError, ValueError):
                raise ValueError(
                    "Ingresá un tamaño de mensaje entero válido."
                )

            if not 1 <= custom_size_kib <= 1024:
                raise ValueError(
                    "El tamaño personalizado debe estar entre 1 y 1024 KiB."
                )

            message_size = custom_size_kib * 1024

        else:
            size_data = MESSAGE_SIZES.get(size_option)

            if size_data is None:
                raise ValueError(
                    "Seleccioná un tamaño de mensaje válido."
                )

            message_size = size_data["bytes"]

        # Ejecutar la simulación
        if mode == "individual":
            if scenario not in SCENARIOS:
                raise ValueError(
                    "Seleccioná un escenario válido."
                )

            results = [
                simulation_service.simulate_one(
                    scenario,
                    message_size,
                )
            ]

        elif mode == "compare":
            results = simulation_service.compare(message_size)

        else:
            raise ValueError(
                "Seleccioná un modo de simulación válido."
            )

        # Generar gráficos y mostrar el informe
        charts = report_service.generate_charts(results)

        return render_template(
            "report.html",
            results=results,
            mode=mode,
            message_size=message_size,
            charts=charts,
        )

    except ValueError as error:
        return render_template(
            "index.html",
            message_sizes=MESSAGE_SIZES,
            scenarios=SCENARIOS,
            error=str(error),
        ), 400


if __name__ == "__main__":
    app.run(debug=True)
