from dataclasses import dataclass


@dataclass(frozen=True)
class SimulationResult:
    scenario: str
    message_size: int
    key_exchange_bytes: int
    signature_bytes: int
    encryption_overhead: int

    @property
    def overhead_bytes(self) -> int:
        return (
            self.key_exchange_bytes
            + self.signature_bytes
            + self.encryption_overhead
        )

    @property
    def total_bytes(self) -> int:
        return self.message_size + self.overhead_bytes

    @property
    def overhead_percentage(self) -> float:
        return (self.overhead_bytes / self.message_size) * 100