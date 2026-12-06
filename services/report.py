
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from models.simulation_result import SimulationResult


class ReportService:

    if getattr(sys, "frozen", False):
        CHARTS_DIR = (
            Path(sys.executable).resolve().parent
            / "data"
            / "charts"
        )
    else:
        CHARTS_DIR = (
            Path(__file__).resolve().parent.parent
            / "static"
            / "charts"
        )

    def generate_charts(
        self, results: list[SimulationResult]
    ) -> dict[str, str]:

        if not results:
            raise ValueError("No hay resultados para generar los gráficos.")

        self.CHARTS_DIR.mkdir(parents=True, exist_ok=True)

        scenarios = [result.scenario for result in results]

        # Gráfico 1: volumen total transmitido
        total_bytes = [result.total_bytes for result in results]

        fig, ax = plt.subplots(figsize=(8, 4.5))
        bars = ax.bar(scenarios, total_bytes)

        ax.set_title("Volumen total de información transmitida")
        ax.set_ylabel("Bytes")
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)

        for bar, value in zip(bars, total_bytes):
            ax.annotate(
                f"{value:,} B",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 5),
                textcoords="offset points",
                ha="center",
            )

        fig.tight_layout()
        fig.savefig(
            self.CHARTS_DIR / "total_bytes.png",
            dpi=150,
        )
        plt.close(fig)

        # Gráfico 2: porcentaje de sobrecarga
        overhead = [
            result.overhead_percentage for result in results
        ]

        fig, ax = plt.subplots(figsize=(8, 4.5))
        bars = ax.bar(scenarios, overhead)

        ax.set_title("Sobrecarga de comunicación")
        ax.set_ylabel("Sobrecarga (%)")
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)

        for bar, value in zip(bars, overhead):
            ax.annotate(
                f"{value:.2f}%",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 5),
                textcoords="offset points",
                ha="center",
            )

        fig.tight_layout()
        fig.savefig(
            self.CHARTS_DIR / "overhead_percentage.png",
            dpi=150,
        )
        plt.close(fig)

        return {
            "total_bytes": "charts/total_bytes.png",
            "overhead_percentage": "charts/overhead_percentage.png",
        }
