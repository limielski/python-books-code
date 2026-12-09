from dataclasses import dataclass

@dataclass(frozen=True)
class ArtifactKey:
    kind: str
    serial: int

catalog = {ArtifactKey("amulet", 1): "Amulet ochrony"}
print(catalog[ArtifactKey("amulet", 1)])  # Amulet ochrony
artifacts = {ArtifactKey("amulet", 1), ArtifactKey("amulet", 1)}
print(len(artifacts))  # 1
