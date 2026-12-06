from models.simulation_result import SimulationResult
from strategies.classical import ClassicalStrategy
from strategies.post_quantum import PostQuantumStrategy
from strategies.hybrid import HybridStrategy


class SimulationService:

    def __init__(self):
        self.strategies = {
            "classical": ClassicalStrategy(),
            "post_quantum": PostQuantumStrategy(),
            "hybrid": HybridStrategy(),
        }

    def simulate_one(
        self, scenario: str, message_size: int
    ) -> SimulationResult:

        self._validate_message_size(message_size)

        strategy = self.strategies.get(scenario)

        if strategy is None:
            raise ValueError(f"Escenario desconocido: {scenario}")

        return strategy.simulate(message_size)

    def compare(self, message_size: int) -> list[SimulationResult]:

        self._validate_message_size(message_size)

        return [
            strategy.simulate(message_size)
            for strategy in self.strategies.values()
        ]

    @staticmethod
    def _validate_message_size(message_size: int) -> None:
        if not isinstance(message_size, int) or message_size <= 0:
            raise ValueError("El tamaño del mensaje debe ser un entero positivo.")