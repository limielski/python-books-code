from dataclasses import dataclass

@dataclass(frozen=True)
class SampleKey:
    device_id: int
    reading_id: str

progress = {SampleKey(7, "dragon"): "ukończona"}
print(progress[SampleKey(7, "dragon")])  # ukończona
