from models.simulation_result import SimulationResult
from strategies.base import SimulationStrategy


class HybridStrategy(SimulationStrategy):

    KEY_EXCHANGE_BYTES = 2336
    SIGNATURE_BYTES = 3373
    ENCRYPTION_OVERHEAD_BYTES = 28

    def simulate(self, message_size: int) -> SimulationResult:
        return SimulationResult(
            scenario="Híbrido",
            message_size=message_size,
            key_exchange_bytes=self.KEY_EXCHANGE_BYTES,
            signature_bytes=self.SIGNATURE_BYTES,
            encryption_overhead=self.ENCRYPTION_OVERHEAD_BYTES,
        )