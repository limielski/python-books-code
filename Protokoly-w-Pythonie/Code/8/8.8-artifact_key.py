from dataclasses import dataclass

@dataclass(frozen=True)
class ArtifactKey:
    kind: str
    serial: int

catalog = {ArtifactKey("kwarc", 1): "Próbka kwarcu"}
print(catalog[ArtifactKey("kwarc", 1)])  # Próbka kwarcu
samples = {ArtifactKey("kwarc", 1), ArtifactKey("kwarc", 1)}
print(len(samples))  # 1
