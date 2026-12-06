from abc import ABC, abstractmethod

from models.simulation_result import SimulationResult


class SimulationStrategy(ABC):

    @abstractmethod
    def simulate(self, message_size: int) -> SimulationResult:
        """Calcula los costos de comunicación de un escenario."""
        pass
    